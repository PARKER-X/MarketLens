# 🏗️ ARCHITECTURE.md

## Market Research Automation Engine — System Design

---

# 1. 🎯 System Overview

This system is a **modular analytics pipeline** that transforms raw survey data into:

* Statistical analysis
* Hypothesis testing results
* Behavioral insights
* Market segmentation
* Executive reports

It is designed as a **batch-processing intelligence engine** (not real-time ML inference).

---

# 2. 🧭 High-Level Architecture

```
                ┌─────────────────────┐
                │   User Upload       │
                │ (CSV / Excel file)  │
                └─────────┬───────────┘
                          ↓
                ┌─────────────────────┐
                │  API / CLI Layer    │
                │ (FastAPI / CLI)     │
                └─────────┬───────────┘
                          ↓
        ┌────────────────────────────────────┐
        │        CORE ENGINE PIPELINE        │
        └────────────────────────────────────┘
                          ↓
     ┌───────────────────────────────────────────┐
     │ 1. Schema Detection Engine                │
     │ 2. Data Cleaning & Encoding Layer         │
     │ 3. Hypothesis Generation Engine           │
     │ 4. Statistical Analysis Engine            │
     │ 5. Insight Interpretation Layer           │
     │ 6. Segmentation Engine                    │
     │ 7. Report Generation Engine               │
     └───────────────────────────────────────────┘
                          ↓
                ┌─────────────────────┐
                │ Output Layer        │
                │ - Summary           │
                │ - Full Report       │
                │ - Hypothesis Log    │
                │ - JSON Results      │
                └─────────────────────┘
```

---

# 3. 🧱 System Components

---

## 3.1 Input Layer

### Responsibility:

Accept survey datasets.

### Formats:

* CSV
* Excel (.xlsx)
* Google Forms export

### Validation:

* Column detection
* Missing value check
* Schema verification

---

## 3.2 API / Interface Layer

### Options:

* CLI (initial phase)
* REST API (future SaaS layer)

### Example endpoint:

```
POST /analyze
```

### Input:

* file upload
* optional config

---

## 3.3 Core Engine Pipeline

This is the **brain of the system**.

---

### 3.3.1 Schema Detection Engine

Detects:

* categorical variables
* Likert scales
* matrix blocks
* binary variables

Output:
Structured schema map

---

### 3.3.2 Data Cleaning Layer

Processes:

* Missing values
* Encoding
* Normalization

Tools:

* pandas
* numpy

---

### 3.3.3 Hypothesis Engine

Generates testable hypotheses:

Examples:

* Age → Product interest
* Income → Price sensitivity
* Activity → Protein consumption

Output:
Structured hypothesis list

---

### 3.3.4 Statistical Engine

Runs:

* Chi-square tests
* Correlation analysis
* T-tests / ANOVA
* Factor analysis

Auto-selects method based on variable types.

---

### 3.3.5 Insight Engine (Core Value Layer)

Converts statistical output into:

* Business insights
* Plain English interpretations
* Decision-ready conclusions

Example:

> “Younger consumers are significantly more likely to adopt protein beverages.”

---

### 3.3.6 Segmentation Engine

Uses clustering to group users into:

* Behavioral segments
* Demographic clusters
* Preference groups

Method:

* K-Means clustering (initial version)

---

### 3.3.7 Report Generator

Produces:

* Executive Summary
* Full Research Report
* Hypothesis Table
* Insights Summary

Formats:

* Markdown
* JSON
* PDF (future)

---

# 4. 🔄 Data Flow Diagram

```
        Raw Survey Data
               ↓
        Schema Detection
               ↓
        Data Cleaning
               ↓
        Hypothesis Generator
               ↓
        Statistical Engine
               ↓
        Insight Engine
               ↓
        Segmentation Engine
               ↓
        Report Generator
               ↓
        Final Outputs
```

---

# 5. 🧠 Decision Logic Engine

The system dynamically selects statistical tests:

```
IF categorical + categorical:
    → Chi-square test

IF numeric + numeric:
    → Correlation

IF categorical + numeric:
    → T-test / ANOVA

IF Likert matrix detected:
    → Factor analysis

IF multiple features:
    → Clustering
```

---

# 6. 📦 Output System

Each run produces:

```
/outputs/
  ├── summary.md
  ├── full_report.md
  ├── hypotheses.json
  ├── insights.json
  ├── clusters.json
```

---

# 7. ⚙️ Tech Stack

### Core:

* Python

### Data Processing:

* pandas
* numpy

### Statistics:

* scipy
* statsmodels

### ML:

* scikit-learn

### Reporting:

* Jinja2 (templating)
* Markdown / HTML

---

# 8. 🚀 Deployment Architecture (Future SaaS)

```
Frontend (React / Streamlit)
        ↓
API Gateway (FastAPI)
        ↓
Task Queue (Celery + Redis)
        ↓
Worker Nodes (Python Engine)
        ↓
Storage (S3 / DB)
        ↓
Report Output
```

---

# 9. 🔥 Scalability Strategy

To support 1K+ users:

### Step 1 (MVP)

* Single Python service
* Local processing

### Step 2

* Async job queue
* Separate worker processes

### Step 3

* Horizontal scaling workers
* Cloud storage for datasets

---

# 10. 🧠 Design Principles

* Stateless processing
* Batch-based computation
* Deterministic outputs
* Modular pipelines
* Explainable results (no black box stats)

---

# 11. 📌 Key Design Insight

This system is NOT:

* a BI tool
* a dashboard tool
* a raw statistics engine

It is:

> A decision automation system for survey intelligence.

---

# 12. 🧭 Summary

This architecture ensures:

* Fast computation
* Easy extensibility
* Clear separation of concerns
* SaaS scalability readiness

---

---
```
market-research-engine/
│
├── src/
│   ├── data/
│   │   ├── loader.py
│   │   ├── cleaner.py
│   │
│   ├── schema/
│   │   ├── detector.py
│   │
│   ├── stats/
│   │   ├── chi_square.py
│   │   ├── correlation.py
│   │   ├── t_test.py
│   │   ├── factor_analysis.py
│   │
│   ├── ml/
│   │   ├── clustering.py
│   │
│   ├── insights/
│   │   ├── generator.py
│   │
│   ├── reports/
│   │   ├── builder.py
│
├── configs/
│   ├── config.yaml
│
├── pipelines/
│   ├── main_pipeline.py
│
├── experiments/
│
├── outputs/
│
├── main.py
├── requirements.txt
└── README.md
```
---
