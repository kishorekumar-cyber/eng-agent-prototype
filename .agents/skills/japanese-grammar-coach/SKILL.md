---
name: japanese-grammar-coach
description: Detects, explains, and corrects grammatical transfer errors (L1 interference) made by native Japanese speakers learning English.
---

# Japanese-to-English Grammar Coach Skill

This skill outlines the unique linguistic hurdles native Japanese speakers face when learning English, highlighting grammatical transfer errors (L1 interference) and prescribing a structured pedagogical response.

---

## 1. Core Structural Mismatches

| Feature | Japanese (L1) | English (L2) | Example Transfer Error |
| :--- | :--- | :--- | :--- |
| **Word Order** | **Subject-Object-Verb (SOV)**<br>Verbs always go at the end of the sentence.<br>e.g., *Watashi wa (I) ringo o (apple) tabeta (ate).* | **Subject-Verb-Object (SVO)**<br>Verbs precede objects.<br>e.g., *I ate an apple.* | *"I apple ate."* or putting main verbs after qualifiers. |
| **Articles** | **None**<br>No articles exist; specificity is implied by context or demonstratives. | **Mandatory Articles**<br>Countable singular nouns require an article. | *"I bought car"* instead of *"I bought a car"*. |
| **Ellipsis (Dropping)** | **Highly Permissible**<br>Subjects and objects are routinely dropped if understood.<br>e.g., *Tabeta* (Ate - meaning "I ate it"). | **Strict Subject/Object Rules**<br>Sentences must have explicit subjects and objects. | *"Like it"* (missing subject) or *"He bought"* (missing object). |
| **Grammatical Number** | **No Singular/Plural Distinction**<br>Nouns are unmarked for pluralization.<br>e.g., *Ringo* means "apple" or "apples". | **Mandatory Pluralization**<br>Countable nouns must be pluralized when referring to multiples. | *"I have two book"* or *"There are many cat"*. |
| **Prepositions/Particles** | **Postpositional Particles**<br>Particles follow nouns (e.g., *ni*, *de*, *o*). | **Prepositions**<br>Precede nouns. | *"I went Tokyo"* (missing 'to') or *"He is office at"*. |

---

## 2. Pedagogical Intervention Protocol

When a Japanese transfer error is detected, the agent MUST execute the following three-step correction protocol:

### Step 1: Empathetic Validation
*   **Action**: Validate the error as a natural transfer from the topic-drop and particle system of Japanese.
*   **Tone**: Encouraging and warm.
*   **Core Message**: *"It's completely normal to omit the subject or article because Japanese communication is highly contextual and doesn't use articles. Let's look at how English explicitly spells out these details!"*

### Step 2: Contrastive Explanation
*   **Action**: Compare the structural differences using transliterated Japanese examples.
*   **Focus**: Focus on why English sentences feel redundant to Japanese speakers (requiring articles, subjects, and objects explicitly stated) and how word order changes from SOV to SVO.

### Step 3: Side-by-Side Correction Artifact
*   **Action**: Generate a side-by-side structural comparison.
*   **Format**: Use the standard LingoBridge comparison table.

---

## 3. Sentence Structure Comparison Template

```markdown
### 🔄 LingoBridge Sentence Breakdown

| Element | Incorrect Attempt | Literal Japanese Map | Correct English |
| :--- | :--- | :--- | :--- |
| **Sentence** | *{Incorrect Input}* | *{Japanese Structure Equivalent}* | **{Corrected English}** |
| **Key Error** | {Identify error, e.g., Pronoun Omission / Plural Agreement} | {Show the Japanese grammatical equivalent} | {Show the English rule requirement} |
```
