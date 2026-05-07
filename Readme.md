# 🔵 Career Progression & Promotion Gap Analysis
### Palo Alto Networks — HR Analytics & Retention Optimization

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35-FF4B4B?logo=streamlit)](https://streamlit.io)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.4-F7931E?logo=scikit-learn)](https://scikit-learn.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 📌 Overview

A complete end-to-end **Data Analytics + Machine Learning** portfolio project analyzing
career stagnation, promotion gaps, and retention risks at Palo Alto Networks.

> Traditional attrition models predict **who** leaves.
> This project explains **why** employees disengage — **before** they leave.

---

## 🎯 Business Problem

Organizations fail to retain high-value employees due to:
- 📅 Long promotion gaps (career stagnation)
- 🔒 Role lock-in (stuck in same position for years)
- 📚 Limited training opportunities
- 👔 Poor managerial continuity

---

## 🗂️ Project Structure

```
career_progression_project/
│
├── data/
│   ├── raw_data.xlsx          ← Original dataset
│   └── cleaned_data.csv       ← After feature engineering
│
├── streamlit_app/
│   └── app.py                 ← Interactive Streamlit Dashboard
│
├── sql/
│   └── schema.sql             ← MySQL schema + views + queries
│
├── models/
│   └── clustering_model.pkl   ← Trained K-Means model
│
├── report/
│   └── plots/                 ← EDA & clustering visualizations
│
├── eda_clustering.py          ← Main analysis pipeline
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

| Layer       | Technology                              |
|-------------|------------------------------------------|
| Language    | Python 3.10+                            |
| Data        | Pandas, NumPy                           |
| Viz         | Matplotlib, Seaborn, Plotly             |
| ML          | Scikit-learn (K-Means, Hierarchical)    |
| Dashboard   | Streamlit                               |
| Database    | MySQL                                   |
| Storage     | Excel + CSV                             |

---

## 📊 Dataset

| Field                    | Description                        |
|--------------------------|------------------------------------|
| `YearsSinceLastPromotion`| Core stagnation signal             |
| `YearsInCurrentRole`     | Role lock-in indicator             |
| `TrainingTimesLastYear`  | Learning investment                |
| `YearsWithCurrManager`   | Managerial continuity              |
| `PerformanceRating`      | Output quality                     |
| `Attrition`              | Target outcome (0=Stayed, 1=Left)  |
| **1,470 employees** · **31 base columns** · **50 after feature engineering** |

---

## ⚙️ Engineered Features

| Feature                      | Formula                                          |
|------------------------------|--------------------------------------------------|
| `Promotion_Gap_Ratio`        | YearsSinceLastPromotion / YearsAtCompany         |
| `Role_Stagnation_Index`      | YearsInCurrentRole / YearsAtCompany              |
| `Training_Intensity_Score`   | TrainingTimesLastYear / YearsAtCompany           |
| `Manager_Stability_Indicator`| YearsWithCurrManager / YearsAtCompany            |

---

## 🔬 ML Approach

### K-Means Clustering (K=5)
Employees segmented into 5 career profiles:

| Cluster                  | Key Characteristic                      |
|--------------------------|-----------------------------------------|
| 🟢 Fast-Track Performers | Low promotion gap, high growth          |
| 🔵 Early-Career Explorers| New joiners, high training intensity    |
| ⚪ Stable Contributors   | Long tenure, moderate growth            |
| 🟠 Promotion-Stalled     | High promotion gap, risk of disengagement|
| 🔴 High-Risk Stagnation  | Maximum stagnation signals              |

---

## 📈 Key Insights

- **16.1% attrition rate** — mostly from High-Risk Stagnation cluster
- **513 employees** (34.9%) are retention opportunities — still employed but stagnating
- **291 employees** classified as High Risk — immediate intervention needed
- Employees with **>3 years without promotion** show 2× higher disengagement scores
- Departments with **low manager stability** (< 2 years with same manager) have higher attrition

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/career-progression-pan.git
cd career-progression-pan
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the analysis pipeline
```bash
python eda_clustering.py
```

### 4. Launch the Streamlit dashboard
```bash
cd streamlit_app
streamlit run app.py
```

---

## 🗄️ MySQL Setup

```sql
-- 1. Create database
CREATE DATABASE hr_analytics_db;

-- 2. Run schema
SOURCE sql/schema.sql;

-- 3. Import cleaned CSV
LOAD DATA INFILE 'data/cleaned_data.csv'
INTO TABLE employee_career_data
FIELDS TERMINATED BY ','
IGNORE 1 ROWS;
```

---

## 🌐 Live Demo

👉 **[Click here to view the live Streamlit dashboard](https://YOUR-APP-NAME.streamlit.app)**

---

## 📁 Deliverables

- [x] ✅ Python analysis pipeline (`eda_clustering.py`)
- [x] ✅ Streamlit interactive dashboard (`streamlit_app/app.py`)
- [x] ✅ MySQL schema + analytical views (`sql/schema.sql`)
- [x] ✅ Cleaned dataset with engineered features (`data/cleaned_data.csv`)
- [x] ✅ Clustering model saved (`models/clustering_model.pkl`)
- [x] ✅ 8 EDA + clustering visualizations (`report/plots/`)

---

## 👤 Author

**Sonali Sagar**
Data Analyst | ML Engineer | Portfolio Project

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?logo=linkedin)](https://linkedin.com/in/YOUR_PROFILE)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?logo=github)](https://github.com/YOUR_USERNAME)

---

*Built as part of the Unified Mentor Data Analytics Program*