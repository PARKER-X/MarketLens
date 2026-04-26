# 🧠 ENGINE_DESIGN.md

## Market Research Automation & Statistical Intelligence Engine

---

# 1. 🎯 Purpose of the Engine

This engine converts raw survey data into:

* Statistical analysis (hypothesis testing)
* Behavioral insights
* Market segmentation
* Business recommendations
* Executive-ready reports

It is designed to automatically replicate the work of a **market research analyst + data scientist + consultant**.

---

# 2. ⚙️ Core Philosophy

The engine follows 4 principles:

### 1. Structure-first understanding

Survey data is first classified, not analyzed.

### 2. Automatic method selection

The system decides which statistical test to apply.

### 3. Interpretation over computation

Numbers are never shown alone—always translated into insights.

### 4. Business-first output

Everything maps to decision-making, not statistics.

---

# 3. 🧩 High-Level Pipeline

```
INPUT (CSV / Survey Data)
        ↓
1. Schema Detection
        ↓
2. Data Cleaning & Encoding
        ↓
3. Hypothesis Generation
        ↓
4. Statistical Testing Engine
        ↓
5. Insight Interpretation Layer
        ↓
6. Segmentation & Pattern Discovery
        ↓
7. Report Generator
        ↓
OUTPUT (Summary + Report + Hypotheses)
```

---

# 4. 🧱 Module Breakdown

---

## 4.1 Schema Detection Engine

### Goal:

Understand the structure of survey data.

### Column Types:

* Categorical (Gender, Age, City)
* Ordinal Likert (1–5 scales)
* Matrix Likert (multi-question grids)
* Binary (Yes/No)
* Numeric (Income, Age if numeric)

### Output:

```json id="schema_out"
{
  "categorical": [],
  "ordinal": [],
  "matrix_groups": [],
  "binary": []
}
```

---

## 4.2 Data Encoding Layer

### Purpose:

Convert all inputs into analysis-ready format.

### Rules:

* Likert scales:

  * Strongly Disagree → 1
  * Strongly Agree → 5

* Frequency scales:

  * Never → 0
  * Daily → 5

* Yes/No:

  * Yes → 1
  * No → 0

---

## 4.3 Hypothesis Generation Engine

### Purpose:

Automatically generate testable hypotheses.

### Categories:

#### A. Demographic vs Behavior

* Age → Product interest
* Gender → Consumption behavior

#### B. Income vs Preference

* Income → Price sensitivity

#### C. Lifestyle vs Consumption

* Physical activity → Protein intake

#### D. Perception vs Product

* Importance of health → RTD interest

---

### Output format:

```json id="hypo1"
{
  "hypothesis": "Age affects RTD product interest",
  "test": "chi_square",
  "variables": ["Age", "RTD Interest"]
}
```

---

## 4.4 Statistical Testing Engine

### Auto Test Selection Rules:

| Variable Type A | Variable Type B | Test                 |
| --------------- | --------------- | -------------------- |
| categorical     | categorical     | Chi-square           |
| numeric         | numeric         | Correlation          |
| categorical     | numeric         | T-test / ANOVA       |
| Likert          | Likert          | Correlation / Factor |

---

### Supported Tests:

* Chi-square test → association
* Pearson correlation → relationship strength
* T-test → group comparison
* ANOVA → multi-group comparison
* Factor analysis → latent structure

---

## 4.5 Insight Generation Layer (CORE VALUE)

### Purpose:

Convert statistical output into human-readable insights.

---

### Transformation Rules:

#### Rule 1: Significance

* p < 0.05 → “significant relationship exists”
* p ≥ 0.05 → “no strong evidence of relationship”

---

#### Rule 2: Correlation strength

| Value   | Interpretation |
| ------- | -------------- |
| 0.0–0.2 | weak           |
| 0.2–0.5 | moderate       |
| 0.5+    | strong         |

---

#### Rule 3: Business translation

Example:

### Input:

* Age vs RTD interest
* p = 0.02

### Output:

> Younger consumers show significantly higher interest in RTD protein beverages.

---

## 4.6 Factor Analysis Engine

### Purpose:

Identify hidden psychological drivers.

### Input:

Likert matrix blocks like:

* Motivation
* Preferences
* Product attributes

### Output:

Example:

* Factor 1 → Health Motivation
* Factor 2 → Convenience Preference
* Factor 3 → Taste Sensitivity

---

## 4.7 Segmentation Engine

### Purpose:

Group users into behavioral clusters.

### Method:

* K-Means clustering on normalized features

### Output segments:

* Fitness-driven consumers
* Budget-sensitive users
* Convenience seekers

---

## 4.8 Report Generation Engine

### Output Structure:

---

## 📄 Executive Summary (1 Page)

* Key findings (5–7 bullets)
* Market opportunity
* Consumer segments
* Product recommendations

---

## 📘 Full Report

### Sections:

1. Sample Profile
2. Consumption Behavior
3. Drivers of Behavior (Factor Analysis)
4. Product Preferences
5. Price Sensitivity
6. Market Segmentation
7. Key Insights

---

## 🧪 Hypothesis Log

| Hypothesis         | Test       | p-value | Result    |
| ------------------ | ---------- | ------- | --------- |
| Age → RTD interest | Chi-square | 0.02    | Supported |

---

# 5. 🧠 Decision Engine Logic (CORE BRAIN)

The engine follows this logic:

```
IF categorical vs categorical:
    run chi-square

IF numeric vs numeric:
    run correlation

IF Likert block detected:
    run factor analysis

IF multiple groups exist:
    run segmentation

THEN:
    convert all outputs → insights
```

---

# 6. 📊 Output Philosophy

The system NEVER outputs raw statistics alone.

Instead:

❌ Bad:

* p = 0.03

✅ Good:

* “There is a statistically significant relationship between age and product interest.”

---

# 7. 🔥 Key Differentiator

This engine is not a statistics tool.

It is a:

> “Decision-making automation system for market research”

---

# 8. 🚀 Future Extensions

* Natural language query system:

  * “Why are users not buying RTD drinks?”
* Auto PPT generator
* Cross-survey benchmarking
* AI-generated research reports

---

# 9. 🧭 Summary

This engine transforms:

> Raw survey data → Statistical evidence → Business decisions

---
