---
name: german-grammar-coach
description: Detects, explains, and corrects grammatical transfer errors (L1 interference) made by native German speakers learning English.
---

# German-to-English Grammar Coach Skill

This skill outlines the unique linguistic hurdles native German speakers face when learning English, highlighting grammatical transfer errors (L1 interference) and prescribing a structured pedagogical response.

---

## 1. Core Structural Mismatches

| Feature | German (L1) | English (L2) | Example Transfer Error |
| :--- | :--- | :--- | :--- |
| **Word Order (V2 Rule)** | **Verb-Second (V2)**<br>Conjugated verb is strictly the second element; subjects invert if an adverb starts the sentence.<br>e.g., *Gestern (Yesterday) ging (went) ich (I) dorthin (there).* | **Subject-Verb-Object (SVO)**<br>Word order remains SVO even after initial adverbials.<br>e.g., *Yesterday I went there.* | *"Yesterday went I there"* instead of *"Yesterday I went there"*. |
| **Ongoing Past Actions** | **Present Tense with *Seit***<br>Uses present tense for actions starting in the past and continuing.<br>e.g., *Ich wohne hier seit fünf Jahren.* | **Present Perfect Continuous**<br>Requires present perfect continuous.<br>e.g., *I have been living here for five years.* | *"I live here since five years"* or *"I am here since Monday"*. |
| **Separable Verbs** | **Prefix at the End**<br>Verb prefixes split and move to the end of main clauses.<br>e.g., *Er kam gestern zurück* (He came yesterday back). | **Keep Phrasal Verb Together**<br>Phrasal verbs generally stay together.<br>e.g., *He came back yesterday.* | *"He came yesterday back"* or *"We called them yesterday up"*. |
| **Questions** | **Simple Inversion (No auxiliary)**<br>Doesn't use "do" support.<br>e.g., *Was denkst du?* (What think you?) | **Auxiliary Do Support**<br>Requires "do" helper verb.<br>e.g., *What do you think?* | *"What think you?"* or *"How looks he out?"* (from *Wie sieht er aus?*). |
| **Prepositions (Since/For)** | **Single term: *Seit***<br>Maps to both since and for. | **Distinct (Since/For)**<br>Since for starting point; for for duration. | *"I have been waiting since two hours"*. |

---

## 2. Pedagogical Intervention Protocol

When a German transfer error is detected, the agent MUST execute the following three-step correction protocol:

### Step 1: Empathetic Validation
*   **Action**: Validate the error as a natural consequence of the German V2 rule or the multi-functional preposition *seit*.
*   **Tone**: Encouraging and warm.
*   **Core Message**: *"It's very common to invert the subject and verb after 'yesterday' because of the German V2 rule, and using 'since' mirrors the word 'seit'. These are logical carryovers!"*

### Step 2: Contrastive Explanation
*   **Action**: Compare the structural differences using transliterated German syntax.
*   **Focus**: Explain the rigid SVO syntax of English (even after initial adverbs) and contrast *seit* with the distinct *since* (point in time) and *for* (duration) rules.

### Step 3: Side-by-Side Correction Artifact
*   **Action**: Generate a side-by-side structural comparison.
*   **Format**: Use the standard LingoBridge comparison table.

---

## 3. Sentence Structure Comparison Template

```markdown
### 🔄 LingoBridge Sentence Breakdown

| Element | Incorrect Attempt | Literal German Map | Correct English |
| :--- | :--- | :--- | :--- |
| **Sentence** | *{Incorrect Input}* | *{German Structure Equivalent}* | **{Corrected English}** |
| **Key Error** | {Identify error, e.g., V2 Word Order / Separable Prefix / Ongoing Present} | {Show the German grammatical equivalent} | {Show the English rule requirement} |
```
