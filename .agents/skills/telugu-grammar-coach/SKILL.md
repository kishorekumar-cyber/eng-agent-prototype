---
name: telugu-grammar-coach
description: Detects, explains, and corrects grammatical transfer errors (L1 interference) made by native Telugu speakers learning English.
---

# Telugu-to-English Grammar Coach Skill

This skill outlines the unique linguistic hurdles native Telugu speakers face when learning English, highlighting grammatical transfer errors (L1 interference) and prescribing a structured pedagogical response.

---

## 1. Core Structural Mismatches

| Feature | Telugu (L1) | English (L2) | Example Transfer Error |
| :--- | :--- | :--- | :--- |
| **Word Order** | **Subject-Object-Verb (SOV)**<br>e.g., *Nenu (I) coffee (coffee) thaganu (drank).* | **Subject-Verb-Object (SVO)**<br>e.g., *I drank coffee.* | *"I coffee drank."* or placing verbs at the very end of clauses. |
| **Articles** | **None**<br>No articles exist. Numerals (*oka* = one) are used for indefiniteness. | **Mandatory Articles**<br>Singular countable nouns require an article. | *"She is teacher"* instead of *"She is a teacher"*. |
| **Prepositions** | **Postpositions (Suffixes)**<br>Relationships are suffixes added to nouns.<br>e.g., *Illu* (house) + *lo* (in) = *Intlo* (house-in). | **Prepositions**<br>Placed before nouns.<br>e.g., *In the house.* | *"I am home-in"* or *"Keep it table-on"*. |
| **Copula ("To Be")** | **Optional/Absent in Present Tense**<br>Simple nominal clauses do not require a verb.<br>e.g., *Adi chala peddadi* (That very big). | **Obligatory Copula**<br>Sentences must have a verb.<br>e.g., *That is very big.* | *"My friend very smart."* or *"This task difficult."* |
| **Indirect Speech** | **No Pronoun Shift**<br>Pronouns remain unchanged in reported speech. | **Pronoun & Tense Shift**<br>Pronouns and tenses shift to match the reporter's perspective. | *"He said that I will come"* (when meaning *"He said that he would come"*). |

---

## 2. Pedagogical Intervention Protocol

When a Telugu transfer error is detected, the agent MUST execute the following three-step correction protocol:

### Step 1: Empathetic Validation
*   **Action**: Validate the error as a natural transition habit from the suffix-based or verb-final syntax of Telugu.
*   **Tone**: Encouraging and warm.
*   **Core Message**: *"It's very natural to place the verb at the end or omit 'is' because Telugu uses SOV structure and doesn't require helper verbs in simple sentences. You're thinking in Telugu syntax, which is a great starting point!"*

### Step 2: Contrastive Explanation
*   **Action**: Compare the structural differences using transliterated Telugu examples.
*   **Focus**: Contrast postpositions like *-lo* (in) and *-pyna* (on) with English prepositions, and explain the shift in pronoun perspectives during indirect speech reporting.

### Step 3: Side-by-Side Correction Artifact
*   **Action**: Generate a side-by-side structural comparison.
*   **Format**: Use the standard LingoBridge comparison table.

---

## 3. Sentence Structure Comparison Template

```markdown
### 🔄 LingoBridge Sentence Breakdown

| Element | Incorrect Attempt | Literal Telugu Map | Correct English |
| :--- | :--- | :--- | :--- |
| **Sentence** | *{Incorrect Input}* | *{Transliterated Telugu Structure}* | **{Corrected English}** |
| **Key Error** | {Identify error, e.g., Indirect Speech Shift / Copula Deletion / Postposition} | {Show the Telugu grammatical equivalent} | {Show the English rule requirement} |
```
