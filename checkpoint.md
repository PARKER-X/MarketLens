# 🧱 Market Research Engine — Step-by-Step Build Checkpoints

## ⚡ RULES (IMPORTANT)

* Do NOT move to next step until current step works end-to-end
* Each step must produce a visible output
* Keep everything CLI-based first (no frontend until Step 6)

---

# ✅ PHASE 1 — CORE ENGINE (FOUNDATION)

## ✅ Checkpoint 1: Data Loader

### Goal

Load survey CSV and inspect structure

### Tasks

* Read CSV using pandas
* Print:

  * Columns
  * Data types
  * First 5 rows

### Output

Console preview of dataset

### Done when

* You can run:

```bash
python main.py data.csv
```

and see structured output

---

## ✅ Checkpoint 2: Data Cleaning + Encoding

### Goal

Convert raw survey into usable format

### Tasks

* Handle missing values
* Convert Likert → numeric (1–5)
* Normalize frequency scales
* Keep categorical columns intact

### Output

Cleaned dataframe

### Done when

* No string-based Likert values remain
* All analysis-ready columns are numeric/categorical

---

## ✅ Checkpoint 3: Schema Detection (VERY IMPORTANT)

### Goal

Engine understands survey automatically

### Tasks

Classify columns into:

* categorical
* numeric
* likert
* matrix groups (optional grouping)

### Output

```json
{
  "categorical": ["Gender", "Age"],
  "likert": ["Activity Level", "Protein Intake"],
  "numeric": []
}
```

### Done when

* Your engine correctly identifies ~80% of columns

---

# ✅ PHASE 2 — STATISTICAL ENGINE

## ✅ Checkpoint 4: Chi-Square Engine

### Goal

Test relationships between categorical variables

### Tasks

* Run chi-square for:

  * categorical vs categorical
* Store:

  * p-value
  * significance

### Output

```json
{
  "test": "chi_square",
  "col1": "Age",
  "col2": "RTD Interest",
  "p_value": 0.02,
  "significant": true
}
```

### Done when

* At least 5 hypotheses run automatically

---

## ✅ Checkpoint 5: Correlation Engine

### Goal

Find relationships between numeric/likert variables

### Tasks

* Pearson correlation
* Filter strong correlations (> 0.3)

### Output

List of correlations

### Done when

* You get meaningful relationships (not empty)

---

## ✅ Checkpoint 6: Factor Analysis

### Goal

Extract hidden drivers

### Tasks

* Select Likert blocks
* Run factor analysis (2–4 factors)

### Output

* Factor loadings
* Variable grouping

### Done when

* You can explain factors in plain English

---

# ✅ PHASE 3 — INTELLIGENCE LAYER

## ✅ Checkpoint 7: Hypothesis Generator

### Goal

Auto-create tests

### Tasks

Generate:

* Demographics → behavior
* Lifestyle → consumption
* Preferences → product

### Output

List of hypotheses

### Done when

* At least 20+ hypotheses generated automatically

---

## ✅ Checkpoint 8: Insight Generator (CRITICAL)

### Goal

Convert stats → human insights

### Tasks

* Interpret p-values
* Rank importance
* Generate sentences

### Output

```text
"Age significantly influences willingness to try RTD beverages."
```

### Done when

* Output reads like analyst insights (not numbers)

---

# ✅ PHASE 4 — REPORT SYSTEM

## ✅ Checkpoint 9: Hypothesis Report

### Goal

Structured testing log

### Tasks

* Table of:

  * Hypothesis
  * Test
  * Result
  * Conclusion

### Output

Markdown / JSON

### Done when

* You can export a full hypothesis table

---

## ✅ Checkpoint 10: Executive Summary (1-Pager)

### Goal

Top insights only

### Tasks

* Pick top 5–7 insights
* Add:

  * key findings
  * opportunities
  * segments

### Output

```text
- Strong demand for affordable protein drinks
- Younger users show higher adoption
```

### Done when

* A non-technical person understands it

---

## ✅ Checkpoint 11: Full Report Generator

### Goal

Complete research report

### Tasks

Sections:

1. Sample profile
2. Behavior
3. Drivers
4. Product insights
5. Pricing
6. Segments

### Output

Markdown / HTML report

### Done when

* Report feels like a consulting deliverable

---

# ✅ PHASE 5 — POLISH (OPTIONAL BUT POWERFUL)

## ✅ Checkpoint 12: Charts

### Goal

Visual understanding

### Tasks

* Bar charts
* Heatmaps
* Factor plots

### Done when

* Insights are visually clear

---

## ✅ Checkpoint 13: Streamlit UI

### Goal

Turn into usable app

### Tasks

* File upload
* Show:

  * summary
  * charts
  * report

### Done when

* Non-technical user can use it

---

# 🚀 FINAL OUTPUT STRUCTURE

```bash
/outputs
  ├── summary.md
  ├── report.md
  ├── hypotheses.json
  ├── charts/
```

---

# 🧠 EXECUTION STRATEGY

### Week Plan

**Day 1–2**

* Checkpoint 1–3

**Day 3–4**

* Checkpoint 4–6

**Day 5**

* Checkpoint 7–8

**Day 6**

* Checkpoint 9–11

**Day 7**

* Streamlit UI

---

# ⚠️ COMMON MISTAKES

* ❌ Jumping to UI too early
* ❌ Overbuilding stats methods
* ❌ Ignoring insight generation
* ❌ No hypothesis tracking

---

# 🎯 FINAL GOAL

A system that does:

> Upload survey → Auto analysis → Business insights → Report

---

# 🔥 DEFINITION OF DONE

You are done when:

* A CSV file produces:

  * ✅ Summary
  * ✅ Report
  * ✅ Hypothesis table
* Without manual intervention

---
