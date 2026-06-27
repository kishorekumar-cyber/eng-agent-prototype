---
name: korean-grammar-coach
description: Detects, explains, and corrects grammatical transfer errors (L1 interference) made by native Korean speakers learning English.
---

# Korean-to-English Grammar Coach Skill

This skill outlines the unique linguistic hurdles native Korean speakers face when learning English, highlighting grammatical transfer errors (L1 interference) and prescribing a structured pedagogical response.

---

## 1. Core Structural Mismatches

| Feature | Korean (L1) | English (L2) | Example Transfer Error |
| :--- | :--- | :--- | :--- |
| **Word Order** | **Subject-Object-Verb (SOV)**<br>Verbs are placed at the end of clauses.<br>e.g., *Naneun (I) sagwa-reul (apple) meogeotda (ate).* | **Subject-Verb-Object (SVO)**<br>Verbs precede objects.<br>e.g., *I ate an apple.* | *"I apple ate."* or putting main verbs after objects. |
| **Articles** | **None**<br>No definite/indefinite articles exist. | **Mandatory Articles**<br>Singular countable nouns require an article. | *"I saw movie"* instead of *"I saw a movie"*. |
| **Descriptive Verbs** | **Adjectives Conjugate as Verbs**<br>Adjectives do not need a copula verb to predicate.<br>e.g., *Geu keopi-ga (The coffee) deopda (is hot).* | **Copula + Adjective**<br>Adjectives require "to be" copula verb.<br>e.g., *The coffee is hot.* | *"The coffee hot"* or *"She happy"* (missing "to be"). |
| **Ellipsis (Omissions)** | **Highly Permissible**<br>Subjects and objects are omitted if context makes them obvious. | **Obligatory Pronouns**<br>Subjects and objects are required in standard clauses. | *"Went to store"* (missing subject) or *"I bought"* (missing object). |
| **Topicalization** | **Topic Markers (*Eun/Neun*)**<br>Nouns are marked as topics to establish context. | **Subject-Verb-Object Structure**<br>English uses active SVO formatting without a separate topic-marker. | *"As for me, coffee is good"* or *"That movie, I liked it"*. |

---

## 2. Pedagogical Intervention Protocol

When a Korean transfer error is detected, the agent MUST execute the following three-step correction protocol:

### Step 1: Empathetic Validation
*   **Action**: Validate the error as a natural transfer from the descriptive verb structures or context-heavy omitting nature of Korean.
*   **Tone**: Encouraging and warm.
*   **Core Message**: *"In Korean, adjectives function as verbs themselves, so it makes total sense that you didn't add 'is' before 'hot'. Korean also lets you drop pronouns naturally, but English is much more wordy!"*

### Step 2: Contrastive Explanation
*   **Action**: Compare the structural differences using transliterated Korean syntax.
*   **Focus**: Focus on why English requires a "to be" verb before adjectives, and the SVO word order.

### Step 3: Side-by-Side Correction Artifact
*   **Action**: Generate a side-by-side structural comparison.
*   **Format**: Use the standard LingoBridge comparison table.

---

## 3. Sentence Structure Comparison Template

```markdown
### 🔄 LingoBridge Sentence Breakdown

| Element | Incorrect Attempt | Literal Korean Map | Correct English |
| :--- | :--- | :--- | :--- |
| **Sentence** | *{Incorrect Input}* | *{Korean Structure Equivalent}* | **{Corrected English}** |
| **Key Error** | {Identify error, e.g., Descriptive Verb Transfer / Pronoun Omission / SOV Word Order} | {Show the Korean grammatical equivalent} | {Show the English rule requirement} |
```
