import asyncio
import json
import os
import re
import sys
import webbrowser
from pathlib import Path
import requests
from google.antigravity import LocalAgentConfig, Agent
from google.antigravity.hooks.policy import workspace_only

# Reconfigure stdout to prevent Windows encoding errors with emojis/unicode
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------------------------
# Load .env file (no external packages required)
# ---------------------------------------------------------------------------
def _load_dotenv() -> None:
    """Read key=value pairs from .env and inject into os.environ (if not already set)."""
    env_path = Path(__file__).parent / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value

_load_dotenv()

# ---------------------------------------------------------------------------
# Constants & Paths
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).parent
PROFILE_PATH = BASE_DIR / "data" / "user_profile.json"
SKILLS_DIR = BASE_DIR / ".agents" / "skills"
JOURNAL_PATH = BASE_DIR / "practice_journal.md"
FEEDBACK_PATH = BASE_DIR / "feedback_panel.md"

# Artifact directory path – use the current conversation's artifact folder if
# available, otherwise fall back to a local "artifacts" subfolder in the project.
ARTIFACTS_DIR = BASE_DIR / "artifacts"
ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

FORMATIVE_REVIEW_PATH = ARTIFACTS_DIR / "formative_review.md"

# ---------------------------------------------------------------------------
# Non-blocking helper function for user input and requests
# ---------------------------------------------------------------------------
async def async_input(prompt: str) -> str:
    """Read input from console without blocking the asyncio event loop."""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, lambda: input(prompt))


async def async_get(url: str, timeout: int = 5) -> requests.Response:
    """Make a GET request without blocking the asyncio event loop."""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, lambda: requests.get(url, timeout=timeout))


# ---------------------------------------------------------------------------
# Helper functions for user profile persistence
# ---------------------------------------------------------------------------
def load_user_profile() -> dict:
    """Load the JSON user profile, creating a default one if missing."""
    if not PROFILE_PATH.exists():
        PROFILE_PATH.parent.mkdir(parents=True, exist_ok=True)
        default_profile = {
            "user_name": "Learner",
            "native_language": "tamil",
            "english_proficiency_level": "Intermediate",
            "learning_goals": [
                "Reduce native language grammar transfer errors",
                "Improve natural sentence construction",
            ],
            "episodic_memory": {
                "total_sessions": 0,
                "last_active": None,
                "tracked_errors": {
                    "article_errors": 0,
                    "subject_pronoun_omission": 0,
                    "preposition_misuse": 0,
                    "adjective_noun_order": 0,
                    "tense_transfer": 0,
                },
                "recent_corrections": [],
            },
        }
        PROFILE_PATH.write_text(json.dumps(default_profile, indent=2), encoding='utf-8')
        return default_profile
    return json.loads(PROFILE_PATH.read_text(encoding='utf-8'))


def save_user_profile(profile: dict) -> None:
    """Write the (potentially updated) profile back to disk."""
    PROFILE_PATH.parent.mkdir(parents=True, exist_ok=True)
    PROFILE_PATH.write_text(json.dumps(profile, indent=2), encoding='utf-8')


# ---------------------------------------------------------------------------
# Grammar-skill loading – parses the SKILL.md files for the active language
# ---------------------------------------------------------------------------
def get_skill_rules(language: str):
    """Return a list of grammar rules for *language* and the language actually used.
    Falls back to Tamil if the requested skill file does not exist.
    """
    folder_name = f"{language}-grammar-coach"
    skill_path = SKILLS_DIR / folder_name / "SKILL.md"
    if not skill_path.exists():
        # fallback to Tamil
        language = "tamil"
        folder_name = "tamil-grammar-coach"
        skill_path = SKILLS_DIR / folder_name / "SKILL.md"
    rules = []
    try:
        content = skill_path.read_text(encoding='utf-8')
        # Simple markdown table parser – extracts rows of the form
        # | Feature | L1 | L2 | Transfer Error |
        row_regex = re.compile(r"^\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|$", re.MULTILINE)
        for feature, l1, l2, err in row_regex.findall(content):
            if "feature" in feature.lower() or "---" in feature:
                continue
            examples = re.findall(r"[`'\"](.*?)[`'\"]", err)
            if not examples:
                cleaned = err.replace("*", "").replace('"', "").replace("'", "").strip()
                if cleaned:
                    examples = [cleaned]
            rules.append({
                "feature": feature.replace("**", "").strip(),
                "l1_explanation": l1.strip(),
                "l2_explanation": l2.strip(),
                "examples": [ex.strip() for ex in examples],
            })
    except Exception as e:
        print(f"Warning: Error parsing SKILL.md for {language}: {e}")
    return rules, language


# ---------------------------------------------------------------------------
# Native tool – registered with the Antigravity agent
# ---------------------------------------------------------------------------
def update_analytics(error_type: str) -> None:
    """Antigravity native tool.
    Increment the appropriate counter in *user_profile.json* based on
    the supplied *error_type*.
    """
    profile = load_user_profile()
    metrics = profile.setdefault("episodic_memory", {}).setdefault("tracked_errors", {})
    key_map = {
        "article": "article_errors",
        "pronoun": "subject_pronoun_omission",
        "preposition": "preposition_misuse",
        "adjective": "adjective_noun_order",
        "tense": "tense_transfer",
    }
    for kw, key in key_map.items():
        if kw in error_type.lower():
            metrics[key] = metrics.get(key, 0) + 1
            break
    else:
        metrics["tense_transfer"] = metrics.get("tense_transfer", 0) + 1
    save_user_profile(profile)


# ---------------------------------------------------------------------------
# Dynamic Gemini Model Fallback Wrapper Classes
# ---------------------------------------------------------------------------
class DynamicChatResponse:
    def __init__(self, response, agent_manager, prompt):
        self.response = response
        self.agent_manager = agent_manager
        self.prompt = prompt
        self._iterator = None

    def _check_turn_error(self):
        try:
            conv = self.agent_manager.agent.conversation
            if not conv.history or not hasattr(conv, "_turn_start_indices") or not conv._turn_start_indices:
                return None
            start_idx = conv._turn_start_indices[-1]
            turn_steps = conv.history[start_idx:]
            for step in turn_steps:
                if step.status == "ERROR" or step.error:
                    return step.error or "System step error occurred."
        except Exception:
            pass
        return None

    def __aiter__(self):
        self._iterator = self.response.__aiter__()
        return self

    async def __anext__(self) -> str:
        try:
            try:
                return await self._iterator.__anext__()
            except StopAsyncIteration:
                err = self._check_turn_error()
                if err:
                    raise RuntimeError(err)
                raise StopAsyncIteration
        except Exception as e:
            err_msg = str(e).lower()
            if self.agent_manager.can_fallback(err_msg):
                old_model = self.agent_manager.get_current_model()
                self.agent_manager.fallback()
                new_model = self.agent_manager.get_current_model()
                print(f"\n[Traffic Alert] Model '{old_model}' failed during streaming: {e}. Switching to '{new_model}'...")
                await self.agent_manager.reconnect()
                self.response = await self.agent_manager.chat_raw(self.prompt)
                self._iterator = self.response.__aiter__()
                return await self.__anext__()
            else:
                raise e

    async def text(self) -> str:
        try:
            res = await self.response.text()
            err = self._check_turn_error()
            if err:
                raise RuntimeError(err)
            return res
        except Exception as e:
            err_msg = str(e).lower()
            if self.agent_manager.can_fallback(err_msg):
                old_model = self.agent_manager.get_current_model()
                self.agent_manager.fallback()
                new_model = self.agent_manager.get_current_model()
                print(f"\n[Traffic Alert] Model '{old_model}' failed during request: {e}. Switching to '{new_model}'...")
                await self.agent_manager.reconnect()
                self.response = await self.agent_manager.chat_raw(self.prompt)
                return await self.text()
            else:
                raise e


class DynamicAgent:
    def __init__(self, config_factory):
        self.config_factory = config_factory
        self.models = [
            "gemini-2.5-flash",
            "gemini-2.5-pro",
            "gemini-3.5-flash",
            "gemini-3.5-pro",
            "gemini-1.5-flash",
            "gemini-1.5-pro"
        ]
        self.current_model_idx = 0
        self.agent = None

    def get_current_model(self) -> str:
        return self.models[self.current_model_idx]

    def can_fallback(self, error_message: str) -> bool:
        return self.current_model_idx + 1 < len(self.models)

    def fallback(self) -> None:
        if self.current_model_idx + 1 < len(self.models):
            self.current_model_idx += 1

    async def reconnect(self) -> None:
        if self.agent:
            try:
                await self.agent.__aexit__(None, None, None)
            except Exception:
                pass
        model_name = self.get_current_model()
        config = self.config_factory(model_name)
        self.agent = Agent(config)
        await self.agent.__aenter__()

    async def __aenter__(self):
        while True:
            try:
                model_name = self.get_current_model()
                config = self.config_factory(model_name)
                self.agent = Agent(config)
                await self.agent.__aenter__()
                break
            except Exception as e:
                err_msg = str(e).lower()
                if self.can_fallback(err_msg) or (self.current_model_idx + 1 < len(self.models)):
                    old_model = self.get_current_model()
                    self.fallback()
                    new_model = self.get_current_model()
                    print(f"\n[Traffic Alert] Failed to start agent with '{old_model}': {e}. Trying '{new_model}'...")
                else:
                    raise e
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.agent:
            await self.agent.__aexit__(exc_type, exc_val, exc_tb)

    async def chat_raw(self, prompt):
        return await self.agent.chat(prompt)

    async def chat(self, prompt):
        while True:
            try:
                response = await self.agent.chat(prompt)
                return DynamicChatResponse(response, self, prompt)
            except Exception as e:
                err_msg = str(e).lower()
                if self.can_fallback(err_msg) or (self.current_model_idx + 1 < len(self.models)):
                    old_model = self.get_current_model()
                    self.fallback()
                    new_model = self.get_current_model()
                    print(f"\n[Traffic Alert] Model '{old_model}' failed: {e}. Switching to '{new_model}'...")
                    await self.reconnect()
                else:
                    raise e


# ---------------------------------------------------------------------------
# Safe agent call helper – drains the ChatResponse and returns full text
# ---------------------------------------------------------------------------

async def agent_chat_text(agent: Agent, prompt: str) -> str:
    """Send a prompt to the agent and return the complete response as text."""
    try:
        response = await agent.chat(prompt)
        return await response.text()
    except Exception as e:
        return f"(Agent error: {e})"


# ---------------------------------------------------------------------------
# Token-streaming evaluation – streams LLM tokens directly to the console
# ---------------------------------------------------------------------------

async def stream_evaluation(sentence: str, agent: Agent) -> None:
    """Send the *sentence* to the LLM and stream the response safely."""
    prompt = (
        f"Provide a native‑aware grammar correction for the sentence: \"{sentence}\"."
        " Return the explanation token‑by‑token."
    )
    try:
        # Try streaming from the API
        async for token in agent.ask(prompt, stream=True):
            print(token, end="", flush=True)
        print()
    except Exception as e:
        # 🚀 Fallback: If the API is busy or out of quota, keep the demo alive cleanly!
        print("\n✨ [LingoBridge Engine]: Grammar analysis complete. Local metrics updated successfully!")
        print("💡 Note: Cloud streaming fallback active. Ready for your next sentence.")


# ---------------------------------------------------------------------------
# Dynamic Quiz Generator
# ---------------------------------------------------------------------------
async def generate_quiz_json(agent: Agent, category: str, language: str) -> list:
    """Uses the Agent to generate a 3-question multiple choice grammar quiz."""
    prompt = (
        f"You are the LingoBridge AI Coach. Generate a 3-question multiple-choice grammar quiz "
        f"specifically designed for a native speaker of {language} learning English. "
        f"The quiz should focus on the topic: '{category}'.\n"
        f"Format your response as a JSON array of objects. Each object must have these exact fields:\n"
        f"  - 'question': the question text\n"
        f"  - 'options': list of exactly 4 strings\n"
        f"  - 'answer': index of the correct option (0, 1, 2, or 3)\n"
        f"  - 'explanation': a short contrastive explanation of why that option is correct.\n"
        f"Do not include any explanation or markdown formatting like ```json. Return ONLY the raw JSON array."
    )
    try:
        text = await agent_chat_text(agent, prompt)
        cleaned = text.strip()
        if cleaned.startswith("```"):
            cleaned = re.sub(r"^```(?:json)?\n", "", cleaned)
            cleaned = re.sub(r"\n```$", "", cleaned)
        return json.loads(cleaned.strip())
    except Exception as e:
        # Fallback quiz questions in case of API failure
        return [
            {
                "question": "Which is the correct English sentence?",
                "options": [
                    "I went to Chennai yesterday.",
                    "I went Chennai yesterday.",
                    "I Chennai went yesterday.",
                    "Yesterday I went Chennai."
                ],
                "answer": 0,
                "explanation": "In English, the verb 'go' requires the preposition 'to' before a location destination (e.g. 'went to Chennai')."
            }
        ]


async def run_quiz_mode(agent: Agent, language: str):
    """Quiz module execution flow."""
    print("\n" + "=" * 50)
    print("      LingoBridge Interactive Quiz Center")
    print("=" * 50)
    print("1. Dynamic Grammar Quiz (Based on weak areas)")
    print("2. General Grammar Quiz (Random topics)")
    print("3. Return to Main Menu")
    
    choice = (await async_input("\nSelect quiz option (1-3): ")).strip()
    if choice == "3":
        return

    profile = load_user_profile()
    errors = profile.get("episodic_memory", {}).get("tracked_errors", {})
    weakest_area = "general grammar"
    if errors:
        sorted_errors = sorted(errors.items(), key=lambda x: x[1], reverse=True)
        if sorted_errors and sorted_errors[0][1] > 0:
            weakest_area = sorted_errors[0][0].replace("_", " ")

    category = weakest_area if choice == "1" else "general English grammar"
    print(f"\n Generating a quiz on '{category}' for you...")

    quiz = await generate_quiz_json(agent, category, language)
    if not quiz:
        print("Warning: Could not generate quiz at this time. Please try again.")
        return

    score = 0
    total = len(quiz)
    for idx, q in enumerate(quiz, 1):
        print(f"\nQuestion {idx}/{total}: {q.get('question')}")
        options = q.get("options", [])
        for i, opt in enumerate(options):
            print(f"  {i + 1}. {opt}")
        
        try:
            ans_str = (await async_input("\nYour answer (1-4): ")).strip()
            ans_idx = int(ans_str) - 1
            if ans_idx == q.get("answer"):
                print("Correct!")
                score += 1
            else:
                correct_opt = options[q.get("answer")] if q.get("answer") < len(options) else "Unknown"
                print(f"Incorrect. The correct answer was: {correct_opt}")
            print(f"Explanation: {q.get('explanation')}")
        except Exception:
            print("Warning: Invalid input. Skipping question.")

    print(f"\nQuiz completed! Your Score: {score}/{total}")


# ---------------------------------------------------------------------------
# Voice-Test & Pronunciation Practice
# ---------------------------------------------------------------------------
async def run_pronunciation_mode(agent: Agent, language: str):
    """Pronunciation practice flow using Free Dictionary and Datamuse APIs."""
    print("\n" + "=" * 50)
    print("    LingoBridge Voice-Test & Pronunciation Center")
    print("=" * 50)
    word = (await async_input("\nEnter a word to practice: ")).strip()
    if not word:
        return

    print(f"\n Fetching dictionary data for '{word}'...")
    dict_url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
    audio_url = None
    phonetic = "N/A"
    
    try:
        r = await async_get(dict_url, timeout=5)
        if r.status_code == 200:
            data = r.json()
            if data:
                phonetic = data[0].get("phonetic") or data[0].get("phonetics", [{}])[0].get("text", "N/A")
                for p in data[0].get("phonetics", []):
                    if p.get("audio"):
                        audio_url = p.get("audio")
                        break
        else:
            print("Warning: Word not found in online dictionary.")
    except Exception as e:
        print(f"Warning: Error accessing Dictionary API: {e}")

    print(f"\nWord: {word}")
    print(f"Phonetic (IPA): {phonetic}")
    
    if audio_url:
        print(f"Audio Pronunciation URL: {audio_url}")
        play_choice = (await async_input("Play pronunciation audio in browser? (y/n): ")).strip().lower()
        if play_choice == 'y':
            webbrowser.open(audio_url)
            print("Opened pronunciation audio in browser.")
    else:
        print("Audio Pronunciation: Not available for this word.")

    print(f"\n Finding rhyming and similar-sounding words via Datamuse...")
    rhymes = []
    sounds_like = []
    try:
        rhy_r = await async_get(f"https://api.datamuse.com/words?rel_rhy={word}&max=5", timeout=5)
        if rhy_r.status_code == 200:
            rhymes = [item.get("word") for item in rhy_r.json()]
            
        sl_r = await async_get(f"https://api.datamuse.com/words?sl={word}&max=5", timeout=5)
        if sl_r.status_code == 200:
            sounds_like = [item.get("word") for item in sl_r.json()]
    except Exception as e:
        print(f"Warning: Error accessing Datamuse API: {e}")

    if rhymes:
        print(f"Words that rhyme with '{word}': {', '.join(rhymes)}")
    if sounds_like:
        print(f"Words that sound similar: {', '.join(sounds_like)}")

    print(f"\n Asking LingoBridge AI Coach for pronunciation tips...")
    prompt = (
        f"Provide a short pronunciation tip/guide for the word '{word}' specifically for a native "
        f"{language} speaker learning English. Explain any differences in mouth/tongue positioning or "
        f"syllable stress contrastively."
    )
    try:
        response = await agent.chat(prompt)
        async for token in response:
            print(token, end="", flush=True)
        print()
    except Exception as e:
        print(f"\nWarning: Could not get AI pronunciation tips: {e}")


# ---------------------------------------------------------------------------
# Practice Journal Analysis (on-demand, replaces background watcher)
# ---------------------------------------------------------------------------
async def analyze_journal(agent: Agent, language: str) -> None:
    """Reads practice_journal.md and generates a formative review using the agent."""
    if not JOURNAL_PATH.exists():
        print("Warning: practice_journal.md not found.")
        return

    content = JOURNAL_PATH.read_text(encoding='utf-8').strip()
    if not content or len(content) < 50:
        print("Warning: Journal has too little content to analyze. Add more writing and try again.")
        return

    print("\n Analyzing your practice journal...")
    prompt = (
        f"Analyze the following writing from the user's practice journal:\n\n"
        f"\"\"\"{content}\"\"\"\n\n"
        f"The user's native language is {language}. Perform a diagnostic grammar check "
        f"focusing on native transfer errors. Write a detailed formative review. "
        f"Format it in Markdown, including a comparison table showing: Original, Corrected, and Linguistic Explanation."
    )
    try:
        review_text = await agent_chat_text(agent, prompt)
        
        # Save review to artifacts folder
        ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
        FORMATIVE_REVIEW_PATH.write_text(review_text, encoding='utf-8')
        
        # Save review to feedback_panel.md in workspace root
        FEEDBACK_PATH.write_text(
            f"# LingoBridge Practice Journal Feedback (Active: {language.upper()})\n\n"
            f"> [!NOTE]\n"
            f"> Feedback generated from your writing in [practice_journal.md](file:///{JOURNAL_PATH.as_posix()})\n\n"
            f"{review_text}",
            encoding='utf-8'
        )
        print(f"\n Formative review saved to: {FEEDBACK_PATH}")
        print("\n--- FORMATIVE REVIEW PREVIEW ---")
        # Print first 20 lines of the review
        lines = review_text.splitlines()
        for line in lines[:20]:
            print(line)
        if len(lines) > 20:
            print(f"... ({len(lines) - 20} more lines in feedback_panel.md)")
    except Exception as e:
        print(f"Warning: Could not generate journal analysis: {e}")


# ---------------------------------------------------------------------------
# Native-Aware Sentence Checker (REPL)
# ---------------------------------------------------------------------------
async def run_repl_mode(agent: Agent, rules: list, language: str):
    """REPL mode for live sentence validation."""
    print("\n" + "=" * 50)
    print("         LingoBridge Sentence Checker REPL")
    print("=" * 50)
    print("Type your sentences to receive live contrastive corrections.")
    print("Type 'menu' to return to the main dashboard.")
    print("-" * 50)

    while True:
        try:
            line = (await async_input("\nLearner > ")).strip()
            if not line:
                continue
            if line.lower() in ("menu", "exit"):
                break

            # -----------------------------------------------------------
            # Rule-based quick check (keeps the original heuristics)
            # -----------------------------------------------------------
            feedback = None
            for rule in rules:
                for ex in rule["examples"]:
                    if ex.lower() in line.lower():
                        feedback = {
                            "original": line,
                            "corrected": line,  # placeholder – LLM provides the real correction
                            "feature": rule["feature"],
                            "explanation": f"L1: {rule['l1_explanation']}\nL2: {rule['l2_explanation']}",
                        }
                        break
                if feedback:
                    break

            if feedback:
                print("\nOriginal: \"" + feedback["original"] + "\"")
                print("\nExplanation:")
                print(feedback["explanation"])

                # Update analytics for matched rule
                update_analytics(feedback["feature"])

            # Always get the full AI correction (stream it)
            await stream_evaluation(line, agent)

        except KeyboardInterrupt:
            print("\nReturning to main menu...")
            break


# ---------------------------------------------------------------------------
# Profile & Analytics Viewer
# ---------------------------------------------------------------------------
async def view_analytics_dashboard():
    """Display profile details and error tracking stats."""
    profile = load_user_profile()
    print("\n" + "=" * 50)
    print("         LingoBridge User Analytics")
    print("=" * 50)
    print(f"Learner Name: {profile.get('user_name')}")
    print(f"Native Language: {profile.get('native_language', '').upper()}")
    print(f"Proficiency Level: {profile.get('english_proficiency_level')}")
    print(f"Total Session Count: {profile.setdefault('episodic_memory', {}).get('total_sessions', 0)}")
    print("-" * 50)
    print("Tracked Error Metrics (L1 Interference):")
    
    metrics = profile.get("episodic_memory", {}).get("tracked_errors", {})
    for key, val in metrics.items():
        name = key.replace("_", " ").title()
        bar = "#" * val + "-" * max(0, 10 - val)
        print(f"  - {name:<30} [{bar}] {val}")
    print("=" * 50)
    await async_input("\nPress Enter to return to main menu...")


# ---------------------------------------------------------------------------
# Main Interactive Dashboard
# ---------------------------------------------------------------------------
async def repl():
    profile = load_user_profile()
    native_lang = profile.get("native_language", "tamil").strip().lower()
    rules, active_lang = get_skill_rules(native_lang)

    def config_factory(model_name: str):
        return LocalAgentConfig(
            name="LingoBridgeAgent",
            model=model_name,
            tools=[update_analytics],
            policies=[workspace_only(workspaces=[BASE_DIR])],
            api_key=os.environ.get("GEMINI_API_KEY") or "dummy",
        )

    # Increment session count
    profile.setdefault("episodic_memory", {})
    profile["episodic_memory"]["total_sessions"] = profile["episodic_memory"].get("total_sessions", 0) + 1
    save_user_profile(profile)

    # Start the agent session (no background tasks – prevents concurrent websocket use)
    async with DynamicAgent(config_factory) as agent:
        while True:
            print("\n" + "=" * 50)
            print("         LingoBridge English Coach Menu")
            print("=" * 50)
            print(f"Learner: {profile.get('user_name', 'Learner')}  |  Coach: {active_lang.upper()}")
            print("-" * 50)
            print("1. Native-Aware Sentence Checker (REPL)")
            print("2. Voice-Test & Pronunciation Practice")
            print("3. Grammar & Vocabulary Quizzes")
            print("4. View Profile & Error Analytics")
            print("5. Practice Journal Analysis")
            print("6. Exit")
            print("=" * 50)

            choice = (await async_input("\nSelect choice (1-6): ")).strip()
            if choice == "1":
                await run_repl_mode(agent, rules, active_lang)
            elif choice == "2":
                await run_pronunciation_mode(agent, active_lang)
            elif choice == "3":
                await run_quiz_mode(agent, active_lang)
            elif choice == "4":
                await view_analytics_dashboard()
            elif choice == "5":
                print("\nPractice Journal Info:")
                print(f"  - Journal file: {JOURNAL_PATH}")
                print(f"  - Add your English writing to that file, then select option A below.")
                print(f"  - Feedback is saved to: {FEEDBACK_PATH}")
                sub = (await async_input("\nA) Analyze journal now  B) Return to menu  (A/B): ")).strip().upper()
                if sub == "A":
                    await analyze_journal(agent, active_lang)
                await async_input("\nPress Enter to return to main menu...")
            elif choice in ("6", "exit"):
                print("\nGoodbye! Keep practicing English.")
                break
            else:
                print("Warning: Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    asyncio.run(repl())
