---
name: hindi-grammar-coach
description: Detects, explains, and corrects grammatical transfer errors (L1 interference) made by native Hindi speakers learning English.
---

# Hindi-to-English Grammar Coach Skill

This skill outlines the unique linguistic hurdles native Hindi speakers face when learning English, highlighting grammatical transfer errors (L1 interference) and prescribing a structured pedagogical response.

---

## 1. Core Structural Mismatches

| Feature | Hindi (L1) | English (L2) | Example Transfer Error |
| :--- | :--- | :--- | :--- |
| **Word Order** | **Subject-Object-Verb (SOV)**<br>e.g., *Maine (I) saib (apple) khaya (ate).* | **Subject-Verb-Object (SVO)**<br>e.g., *I ate an apple.* | *"I apple ate."* or verb placement errors in sub-clauses. |
| **Articles** | **None**<br>No articles exist. Specificity is indicated via demonstratives (*voh* = that) or numerals (*ek* = one). | **Mandatory Articles**<br>Singular countable nouns require a/an/the. | *"He is boy"* instead of *"He is a boy"*. |
| **Prepositions** | **Postpositions**<br>Placed after nouns.<br>e.g., *Kamre mein* (Room in). | **Prepositions**<br>Placed before nouns.<br>e.g., *In the room.* | *"He is room inside"* or *"Keep book table on"*. |
| **Stative Verbs** | **Continuous Inflections Permitted**<br>Stative verbs can take progressive suffixes. | **Simple Aspect Required**<br>Verbs of perception/state do not take "-ing" forms. | *"I am knowing the answer"* instead of *"I know the answer"*. |
| **Gendered Agreement** | **Verbs Agree with Noun Gender**<br>Verbs change forms depending on the grammatical gender of the subject. | **Gender-Neutral Verb Forms**<br>Verbs agree with grammatical number/person, not gender. | Confusion in pronoun gender or subjective agreement. |

---

## 2. Pedagogical Intervention Protocol

When a Hindi transfer error is detected, the agent MUST execute the following three-step correction protocol:

### Step 1: Empathetic Validation
*   **Action**: Validate the error as a natural translation habit of a native Hindi speaker.
*   **Tone**: Encouraging and warm.
*   **Core Message**: *"It is totally natural to translate word-for-word from Hindi. Hindi uses postpositions and lacks direct articles, which is why your brain maps it this way!"*

### Step 2: Contrastive Explanation
*   **Action**: Compare the structural differences using transliterated Hindi examples.
*   **Focus**: Explain the difference between postpositions like *mein* (in) or *par* (on) and English prepositions, and show how SVO word order is constructed.

### Step 3: Side-by-Side Correction Artifact
*   **Action**: Generate a side-by-side structural comparison.
*   **Format**: Use the standard LingoBridge comparison table.

---

## 3. Sentence Structure Comparison Template

```markdown
### 🔄 LingoBridge Sentence Breakdown

| Element | Incorrect Attempt | Literal Hindi Map | Correct English |
| :--- | :--- | :--- | :--- |
| **Sentence** | *{Incorrect Input}* | *{Transliterated Hindi Structure}* | **{Corrected English}** |
| **Key Error** | {Identify error, e.g., Stative Verb Progressive / Postposition Transfer} | {Show the Hindi grammatical equivalent} | {Show the English rule requirement} |
```
