# 📊 Market Research Automation Engine

An automated statistical analysis engine that transforms raw survey data into **actionable insights, hypothesis testing results, and executive reports**.

Built for founders, researchers, and product teams who want **fast, reliable market insights without deep statistical expertise**.

---

## 🚀 Overview

This engine ingests survey datasets (CSV/Excel), automatically detects question types, applies appropriate statistical techniques, and generates:

* 📄 Executive Summary (1-page insights)
* 📘 Full Research Report
* 🧪 Hypothesis Testing Log
* 📈 Statistical Analysis (Chi-square, Correlation, Factor Analysis, etc.)
* 🧠 AI-style Insight Narratives

---

## 🎯 Key Features

### 1. Automatic Survey Understanding

* Detects:

  * Categorical variables (Gender, Age, City)
  * Likert scales (1–5 ratings)
  * Multi-Likert matrices
  * Binary responses
* No manual configuration required

---

### 2. Statistical Analysis Engine

Supports:

* **Chi-Square Tests**

  * Relationship between categorical variables
* **Correlation Analysis**

  * Numeric & Likert relationships
* **T-tests / ANOVA**

  * Group mean comparisons
* **Factor Analysis**

  * Identifies latent drivers (e.g., health, taste, convenience)
* **Clustering (Segmentation)**

  * Groups users into meaningful segments

---

### 3. Hypothesis Generation & Testing

Automatically generates and evaluates hypotheses such as:

* "Age influences product preference"
* "Income affects price sensitivity"
* "Physical activity impacts protein consumption"

Outputs:

* Test type
* p-values
* Significance
* Conclusion (Supported / Not Supported)

---

### 4. Insight Generation Layer (Core Differentiator)

Transforms raw statistical outputs into **plain-English business insights**.

Example:

* ❌ "p = 0.03"
* ✅ "Younger consumers are significantly more likely to try protein supplements"

---

### 5. Report Generation

#### 📄 Executive Summary

* Key insights (5–7 bullets)
* Market opportunities
* Consumer segments
* Pricing signals

#### 📘 Full Report

* Sample profile
* Consumption behavior
* Drivers (Factor Analysis)
* Product preferences
* Price sensitivity
* Segmentation

#### 🧪 Hypothesis Log

| Hypothesis         | Test       | p-value | Result    |
| ------------------ | ---------- | ------- | --------- |
| Age → RTD Interest | Chi-square | 0.02    | Supported |

---

## 🏗️ Architecture

```
engine/
│
├── loader.py              # Data ingestion (CSV/Excel)
├── cleaner.py             # Data cleaning & encoding
├── schema_detector.py     # Question type detection
│
├── analyzer/
│   ├── chi_square.py
│   ├── correlation.py
│   ├── t_test.py
│   ├── factor_analysis.py
│   ├── clustering.py
│
├── hypothesis_engine.py   # Auto hypothesis generation
├── insight_generator.py   # Converts stats → insights
├── report_builder.py      # Builds summary + reports
│
├── templates/             # Report templates (Markdown / HTML)
└── main.py                # Entry point
```

---

## ⚙️ Tech Stack

* Python
* pandas
* SciPy
* statsmodels
* scikit-learn
* Jinja2 (for report templates)

Optional:

* Streamlit (for UI dashboard)

---

## 📥 Input Format

* CSV or Excel file
* Google Forms export supported

Example columns:

* Demographics (Gender, Age, Income)
* Likert scales (1–5)
* Multi-question matrices

---

## 📤 Output

### 1. JSON Output

Structured analysis results for API/frontend use

### 2. Markdown / HTML Report

* Executive summary
* Detailed findings
* Hypothesis results

### 3. (Optional) PDF Report

Export-ready business report

---

## ▶️ Getting Started

### 1. Install dependencies

```bash
pip install pandas scipy statsmodels scikit-learn jinja2
```

---

### 2. Run the engine

```bash
python main.py data.csv
```

---

### 3. Output

```
/outputs
  ├── summary.md
  ├── report.md
  ├── hypotheses.json
```

---

## 🧠 Example Output

### Executive Summary

* Protein consumption is dominated by dairy and pulses
* Younger consumers show higher interest in supplements
* Price sensitivity is a major barrier
* Strong demand for affordable RTD protein beverages

---

### Hypothesis Result

| Hypothesis                      | Result          |
| ------------------------------- | --------------- |
| Age affects RTD interest        | ✅ Supported     |
| Gender affects supplement usage | ❌ Not Supported |

---

## 🔥 Roadmap

* [ ] Auto chart generation (Plotly)
* [ ] AI-generated reports (LLM integration)
* [ ] PPT export
* [ ] API layer (FastAPI)
* [ ] Multi-user SaaS dashboard
* [ ] Benchmarking across datasets

---

## 🧪 Example Use Case

**Protein Consumption Survey (NCR)**

The engine:

* Identifies key consumption patterns
* Detects drivers (health, taste, convenience)
* Segments users
* Recommends product opportunities

---

## ⚠️ Limitations (Current)

* Assumes clean survey structure
* Limited NLP for open-ended responses
* Factor analysis requires numeric encoding

---

## 💡 Vision

To become the **“Stripe for Market Research”**:

> Plug in your survey → Get decisions, not just data.

---

## 📜 License

MIT License

---

## 🤝 Contributing

PRs and ideas are welcome. Focus areas:

* Better insight generation
* Smarter hypothesis selection
* Improved segmentation models

---

## 👤 Author

Built for fast, automated, and scalable market research analysis.

---
