---
name: french-grammar-coach
description: Detects, explains, and corrects grammatical transfer errors (L1 interference) made by native French speakers learning English.
---

# French-to-English Grammar Coach Skill

This skill outlines the unique linguistic hurdles native French speakers face when learning English, highlighting grammatical transfer errors (L1 interference) and prescribing a structured pedagogical response.

---

## 1. Core Structural Mismatches

| Feature | French (L1) | English (L2) | Example Transfer Error |
| :--- | :--- | :--- | :--- |
| **Adjective Order** | **Noun-Adjective**<br>Adjectives typically follow nouns.<br>e.g., *La voiture bleue.* | **Adjective-Noun**<br>Adjectives precede nouns.<br>e.g., *The blue car.* | *"The car blue"* instead of *"The blue car"*. |
| **Verb Tenses (Ongoing Past)** | **Present Tense with *Depuis***<br>Uses present tense for actions starting in the past.<br>e.g., *J'habite ici depuis deux ans.* | **Present Perfect Continuous**<br>Requires present perfect for past-ongoing actions.<br>e.g., *I have been living here for two years.* | *"I live here since two years"* or *"I am here since Monday"*. |
| **Object Pronoun Placement** | **Pre-verbal Pronoun**<br>Pronoun objects precede verbs.<br>e.g., *Je le vois.* | **Post-verbal Pronoun**<br>Pronoun objects follow verbs.<br>e.g., *I see it.* | *"I it see"* instead of *"I see it"*. |
| **Prepositions (For/Since)** | **Single term: *Depuis***<br>Maps to both for and since. | **Distinct (For vs Since)**<br>*For* for duration; *Since* for starting point. | *"I am waiting since three hours"*. |
| **Possessive Nouns** | **Prepositional Genitive**<br>Indicated via "de" (of).<br>e.g., *Le livre de Marie.* | **Possessive 's or of**<br>Uses 's for people.<br>e.g., *Marie's book.* | *"The book of Marie"* instead of *"Marie's book"*. |

---

## 2. Pedagogical Intervention Protocol

When a French transfer error is detected, the agent MUST execute the following three-step correction protocol:

### Step 1: Empathetic Validation
*   **Action**: Validate the error as a natural transfer habit from French sentence structures.
*   **Tone**: Encouraging and warm.
*   **Core Message**: *"It's very common to use present tense with 'since' because French uses 'depuis' in the present tense. It is a logical transition, let's adjust it to the English rule!"*

### Step 2: Contrastive Explanation
*   **Action**: Highlight the contrast using transliterated/French-equivalent examples.
*   **Focus**: Contrast *depuis* with the English *for* vs. *since* distinction, or explain the S-V-O object pronoun position difference.

### Step 3: Side-by-Side Correction Artifact
*   **Action**: Generate a side-by-side structural comparison.
*   **Format**: Use the standard LingoBridge comparison table.

---

## 3. Sentence Structure Comparison Template

```markdown
### 🔄 LingoBridge Sentence Breakdown

| Element | Incorrect Attempt | Literal French Map | Correct English |
| :--- | :--- | :--- | :--- |
| **Sentence** | *{Incorrect Input}* | *{French Structure Equivalent}* | **{Corrected English}** |
| **Key Error** | {Identify error, e.g., Adjective Placement / Present Tense for Ongoing Action} | {Show the French grammatical equivalent} | {Show the English rule requirement} |
```
