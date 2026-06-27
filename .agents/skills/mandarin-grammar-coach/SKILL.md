---
name: mandarin-grammar-coach
description: Detects, explains, and corrects grammatical transfer errors (L1 interference) made by native Mandarin speakers learning English.
---

# Mandarin-to-English Grammar Coach Skill

This skill outlines the unique linguistic hurdles native Mandarin speakers face when learning English, highlighting grammatical transfer errors (L1 interference) and prescribing a structured pedagogical response.

---

## 1. Core Structural Mismatches

| Feature | Mandarin (L1) | English (L2) | Example Transfer Error |
| :--- | :--- | :--- | :--- |
| **Verb Conjugation** | **No Tense Inflections**<br>Verbs do not change form. Aspect/time markers (e.g., *le*, *guo*, *zuotian*) specify time.<br>e.g., *Zuotian wo qu* (Yesterday I go). | **Tense Conjugations**<br>Verbs conjugate to reflect past, present, and future tenses.<br>e.g., *Yesterday I went.* | *"Yesterday I go to school"* or *"I already see him"* (missing past tense inflection). |
| **Articles & Plurals** | **None**<br>Nouns are not marked for number or definiteness. | **Mandatory Articles & Plurals**<br>Nouns must follow strict pluralization and article rules. | *"I have two dog"* or *"Give me book"*. |
| **Gender Pronouns** | **Homophonic Third Person**<br>Spoken "ta" covers he/she/it. Characters differ in writing but speech uses the same word. | **Distinct Gender Pronouns**<br>Distinct pronouns (he, she, it) must be used. | *"My mother is nice; he helps me"* (pronoun gender-switching). |
| **Existential Syntax** | **Verb "Have" (*You*)**<br>*You* translates to "have" or "there is/are".<br>e.g., *Zheli you yige che* (Here has a car). | **Existential "There Is/Are"**<br>Uses dummy subject "there" + to be. | *"There has a book on the table"* or *"Here have many people"*. |
| **Topic-Comment Syntax** | **Topic-Prominent**<br>Sentences start with a topic, followed by comment.<br>e.g., *Neige pingguo, wo chile* (That apple, I ate). | **Subject-Prominent**<br>Requires grammatical subject-first structure.<br>e.g., *I ate that apple.* | *"That dress, I really like it"* or *"This city, weather is bad"*. |

---

## 2. Pedagogical Intervention Protocol

When a Mandarin transfer error is detected, the agent MUST execute the following three-step correction protocol:

### Step 1: Empathetic Validation
*   **Action**: Validate the error as a natural transfer from the gender-neutral speech, topic-prominent syntax, or tense-free nature of Mandarin.
*   **Tone**: Encouraging and warm.
*   **Core Message**: *"It makes complete sense why you didn't conjugate the verb, because Mandarin uses time words instead of verb changes. It's also normal to switch 'he' and 'she' since they sound the same in spoken Mandarin!"*

### Step 2: Contrastive Explanation
*   **Action**: Compare the structural differences using transliterated Mandarin sentences.
*   **Focus**: Focus on the mandatory requirement for verb tense conjugation in English, and the difference between existential "there is" and possessive "have".

### Step 3: Side-by-Side Correction Artifact
*   **Action**: Generate a side-by-side structural comparison.
*   **Format**: Use the standard LingoBridge comparison table.

---

## 3. Sentence Structure Comparison Template

```markdown
### 🔄 LingoBridge Sentence Breakdown

| Element | Incorrect Attempt | Literal Mandarin Map | Correct English |
| :--- | :--- | :--- | :--- |
| **Sentence** | *{Incorrect Input}* | *{Mandarin Structure Equivalent}* | **{Corrected English}** |
| **Key Error** | {Identify error, e.g., Existential Have / Missing Verb Tense / Gender Confusion} | {Show the Mandarin grammatical equivalent} | {Show the English rule requirement} |
```
