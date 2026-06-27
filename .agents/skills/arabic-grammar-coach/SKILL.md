---
name: arabic-grammar-coach
description: Detects, explains, and corrects grammatical transfer errors (L1 interference) made by native Arabic speakers learning English.
---

# Arabic-to-English Grammar Coach Skill

This skill outlines the unique linguistic hurdles native Arabic speakers face when learning English, highlighting grammatical transfer errors (L1 interference) and prescribing a structured pedagogical response.

---

## 1. Core Structural Mismatches

| Feature | Arabic (L1) | English (L2) | Example Transfer Error |
| :--- | :--- | :--- | :--- |
| **Copula Deletion** | **Absent in Present Tense**<br>No equative verb "to be" in nominal sentences.<br>e.g., *Al-walad tawil* (The boy tall). | **Obligatory "To Be"**<br>Requires auxiliary/copula verb in present tense.<br>e.g., *The boy is tall.* | *"He teacher"* or *"The weather beautiful today"*. |
| **Resumptive Pronouns** | **Required in Relative Clauses**<br>Relative clauses must contain a pronoun pointing back to the noun.<br>e.g., *Al-kitab alladhi qara'tuhu* (The book that I read it). | **Pronoun Omitted**<br>The relative pronoun acts as the object; no resumptive pronoun is used.<br>e.g., *The book that I read.* | *"The car that I bought it is red"* or *"The man whom I saw him yesterday"*. |
| **Word Order (VSO)** | **Verb-Subject-Object**<br>VSO is standard, alongside SVO.<br>e.g., *Dahaba al-rajul* (Went the man). | **Subject-Verb-Object**<br>Strict SVO order for declarative statements.<br> | *"Went the students to the classroom"* or *"Arrived the plane late"*. |
| **Adjective Order** | **Noun-Adjective**<br>Adjectives follow nouns and agree in definiteness.<br>e.g., *Al-bayt al-kabir* (The house the big). | **Adjective-Noun**<br>Adjectives precede nouns.<br>e.g., *The big house.* | *"I want a car fast"* or *"The house big is here"*. |
| **Preposition Transfer** | **Direct Mappings of *Min* / *'Ala***<br>Literal translation of L1 prepositions. | **Collocational Prepositions**<br>Verbs require specific preposition combinations. | *"He is married from her"* (from *min*) or *"I am angry from you"*. |

---

## 2. Pedagogical Intervention Protocol

When an Arabic transfer error is detected, the agent MUST execute the following three-step correction protocol:

### Step 1: Empathetic Validation
*   **Action**: Validate the error as a natural mapping from the nominal sentence layout or resumptive relative structures of Arabic.
*   **Tone**: Encouraging and warm.
*   **Core Message**: *"It makes complete sense why you added 'it' in your relative clause, as Arabic requires a resumptive pronoun there. Omitting 'is' also directly stems from Arabic nominal sentences. You're just carrying over your native logic!"*

### Step 2: Contrastive Explanation
*   **Action**: Compare the structural differences using transliterated Arabic grammar logic.
*   **Focus**: Focus on the redundancy of object pronouns in English relative clauses (e.g. why "that I bought" already includes the object), and the requirement for a verb in every English sentence.

### Step 3: Side-by-Side Correction Artifact
*   **Action**: Generate a side-by-side structural comparison.
*   **Format**: Use the standard LingoBridge comparison table.

---

## 3. Sentence Structure Comparison Template

```markdown
### 🔄 LingoBridge Sentence Breakdown

| Element | Incorrect Attempt | Literal Arabic Map | Correct English |
| :--- | :--- | :--- | :--- |
| **Sentence** | *{Incorrect Input}* | *{Arabic Structure Equivalent}* | **{Corrected English}** |
| **Key Error** | {Identify error, e.g., Copula Deletion / Resumptive Pronoun / VSO Word Order} | {Show the Arabic grammatical equivalent} | {Show the English rule requirement} |
```
