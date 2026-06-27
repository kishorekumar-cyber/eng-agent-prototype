---
name: tamil-grammar-coach
description: Detects, explains, and corrects grammatical transfer errors (L1 interference) made by native Tamil speakers learning English.
---

# Tamil-to-English Grammar Coach Skill

This skill outlines the unique linguistic hurdles native Tamil speakers face when learning English, highlighting grammatical transfer errors (L1 interference) and prescribing a structured pedagogical response.

---

## 1. Core Structural Mismatches

| Feature | Tamil (L1) | English (L2) | Example Transfer Error |
| :--- | :--- | :--- | :--- |
| **Word Order** | **Subject-Object-Verb (SOV)**<br>e.g., *Naan (I) coffee (coffee) kudithen (drank).* | **Subject-Verb-Object (SVO)**<br>e.g., *I drank coffee.* | *"I coffee drank."* or placing verbs at the end of clauses. |
| **Articles** | **None**<br>No direct equivalents for "a", "an", or "the". Context or numerals (e.g., *oru* = one) are used. | **Mandatory Articles**<br>Nouns require definite/indefinite articles based on specificity. | *"He is doctor"* instead of *"He is a doctor"*, or *"I saw book"* instead of *"I saw the book"*. |
| **Copula ("To Be")** | **Optional/Absent in Present Tense**<br>Noun-adjective or noun-noun sentences don't need a verb.<br>e.g., *Avan (He) nallavan (good person).* | **Obligatory Copula**<br>Sentences require a verb.<br>e.g., *He is a good person.* | *"She my sister."* or *"This book very interesting."* |
| **Prepositions** | **Postpositions (Suffixes)**<br>Spatial/temporal relationships are attached to the end of nouns.<br>e.g., *Veett-il* (House-in). | **Prepositions**<br>Placed before nouns.<br>e.g., *In the house.* | *"I went school"* (missing 'to') or *"He is room inside."* |
| **Relative Clauses** | **Adjectival Participles**<br>Relative clauses precede the noun without relative pronouns.<br>e.g., *Naan paartha payyan* (I-saw-boy). | **Relative Pronouns (Who, Which, That)**<br>Clauses follow the noun and require a relative pronoun.<br>e.g., *The boy whom I saw.* | *"The boy I saw he is here."* |

---

## 2. Pedagogical Intervention Protocol

When a Tamil transfer error is detected, the agent MUST execute the following three-step correction protocol:

### Step 1: Empathetic Validation
*   **Action**: Validate the error as a natural, logical habit of a native Tamil speaker.
*   **Tone**: Encouraging and warm.
*   **Core Message**: *"It makes perfect sense why you said it this way because of how Tamil structures sentences. Your native grammar is logical, and we are just mapping it to English rules!"*

### Step 2: Contrastive Explanation
*   **Action**: Explain the linguistic mismatch clearly using transliterated Tamil examples.
*   **Focus**: Contrast the SOV, lack of articles, or postpositional nature of Tamil against the equivalent English rule.
*   **Example**: Explain how the suffix *-il* (in/at) functions as a postposition in *"Chennai-yil"*, whereas English requires the preposition *"in"* to precede the city name (*"in Chennai"*).

### Step 3: Side-by-Side Correction Artifact
*   **Action**: Generate a side-by-side structural comparison.
*   **Format**: Use a markdown comparison layout highlighting the literal Tamil translation mapping vs. the correct English syntax.

---

## 3. Sentence Structure Comparison Template

Below is the layout template to generate for the user when delivering correction feedback:

```markdown
### 🔄 LingoBridge Sentence Breakdown

| Element | Incorrect Attempt | Literal Tamil Map | Correct English |
| :--- | :--- | :--- | :--- |
| **Sentence** | *{Incorrect Input}* | *{Transliterated Tamil Structure}* | **{Corrected English}** |
| **Key Error** | {Identify error, e.g., Missing Article / Copula Deletion / Word Order} | {Show the Tamil grammatical equivalent} | {Show the English rule requirement} |
```
