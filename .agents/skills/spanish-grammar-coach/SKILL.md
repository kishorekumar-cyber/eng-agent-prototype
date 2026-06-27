---
name: spanish-grammar-coach
description: Detects, explains, and corrects grammatical transfer errors (L1 interference) made by native Spanish speakers learning English.
---

# Spanish-to-English Grammar Coach Skill

This skill outlines the unique linguistic hurdles native Spanish speakers face when learning English, highlighting grammatical transfer errors (L1 interference) and prescribing a structured pedagogical response.

---

## 1. Core Structural Mismatches

| Feature | Spanish (L1) | English (L2) | Example Transfer Error |
| :--- | :--- | :--- | :--- |
| **Subject Pronouns** | **Pro-drop (Optional Subjects)**<br>Verb inflections convey the subject; pronoun can be omitted.<br>e.g., *Es doctor* (Is doctor). | **Obligatory Subjects**<br>Subjects are mandatory unless imperative.<br>e.g., *He is a doctor.* | *"Is raining"* or *"Went to the beach yesterday"* (missing subject pronoun). |
| **Adjective Order** | **Noun-Adjective**<br>Adjectives follow nouns.<br>e.g., *La casa blanca.* | **Adjective-Noun**<br>Adjectives precede nouns.<br>e.g., *The white house.* | *"I want the house white"* instead of *"I want the white house"*. |
| **Prepositions** | **Preposition "En" Collapse**<br>"En" covers in, on, and at. | **Distinct (In, On, At)**<br>Specific spatial/temporal prepositions. | *"He is sitting in the chair"* (when meaning on) or *"I am at the car"*. |
| **Negation** | **Negative Particle before Verb**<br>"No" placed before the verb.<br>e.g., *Yo no sé.* | **Auxiliary Do + Not**<br>Requires auxiliary do/does/did.<br>e.g., *I do not know.* | *"I no want this"* or *"He no likes apples"*. |
| **Questions** | **Intonation Only**<br>Syntax doesn't change; questions use rising pitch.<br>e.g., *¿Quieres café?* | **Auxiliary Inversion**<br>Requires auxiliary verb inversion (do/does/is/are).<br>e.g., *Do you want coffee?* | *"You live here?"* instead of *"Do you live here?"*. |

---

## 2. Pedagogical Intervention Protocol

When a Spanish transfer error is detected, the agent MUST execute the following three-step correction protocol:

### Step 1: Empathetic Validation
*   **Action**: Validate the error as a logical outcome of Spanish verb conjugation or preposition mappings.
*   **Tone**: Encouraging and warm.
*   **Core Message**: *"In Spanish, verb conjugations are so clear that you don't need pronouns, and 'en' covers so much ground! It makes perfect sense that your brain defaults to that."*

### Step 2: Contrastive Explanation
*   **Action**: Compare the structural differences using transliterated Spanish sentences.
*   **Focus**: Focus on the mandatory nature of English subject pronouns (e.g., why "it" is required in "it is raining") and the auxiliary "do" for negation/questions.

### Step 3: Side-by-Side Correction Artifact
*   **Action**: Generate a side-by-side structural comparison.
*   **Format**: Use the standard LingoBridge comparison table.

---

## 3. Sentence Structure Comparison Template

```markdown
### 🔄 LingoBridge Sentence Breakdown

| Element | Incorrect Attempt | Literal Spanish Map | Correct English |
| :--- | :--- | :--- | :--- |
| **Sentence** | *{Incorrect Input}* | *{Spanish Structure Equivalent}* | **{Corrected English}** |
| **Key Error** | {Identify error, e.g., Pro-drop / Negation Syntax} | {Show the Spanish grammatical equivalent} | {Show the English rule requirement} |
```
