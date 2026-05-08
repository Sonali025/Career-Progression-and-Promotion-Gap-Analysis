# 🔵 Career Progression & Promotion Gap Analysis
### Palo Alto Networks — HR Analytics & Retention Optimization

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Live-FF4B4B?logo=streamlit&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.4-F7931E?logo=scikit-learn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Deployed-brightgreen)
![Unified Mentor](https://img.shields.io/badge/Unified%20Mentor-Internship-orange)

---

## 🌐 Live Dashboard

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://career-progression-and-promotion-gap-analysis.streamlit.app)

🔗 **[Launch Dashboard →](https://career-progression-and-promotion-gap-analysis.streamlit.app)**

---

## 📄 Research Paper

This project is accompanied by a published research paper following IEEE / Springer / Elsevier academic standards.

📖 **[Read the Research Paper →](https://doi.org/10.6084/m9.figshare.32212713)**

> *"Career Progression and Promotion Gap Analysis for Retention Optimization at Palo Alto Networks"*  
> Published on Figshare | DOI: [10.6084/m9.figshare.32212713](https://doi.org/10.6084/m9.figshare.32212713)

---

## 📌 Project Overview

An end-to-end **HR Analytics + Machine Learning** project focused on identifying:

- Career stagnation
- Promotion gaps
- Workforce disengagement risks
- Retention opportunities

The project applies **feature engineering, clustering analysis, promotion risk scoring, and interactive workforce visualization** to help organizations transition from reactive attrition management to proactive career-centric retention planning.

> Traditional attrition models predict **who might leave**.  
> This project explains **why employees may eventually disengage — before they leave**.

---

## 🎯 Business Problem

Palo Alto Networks currently lacks:

- 📅 Visibility into employee career progression patterns
- 🔒 Identification of promotion-stalled employees
- 📚 Early detection of workforce stagnation
- 👔 Personalized retention intervention planning

Without proactive workforce intelligence, organizations struggle to identify employees experiencing long-term career stagnation before disengagement intensifies.

---

## 🎯 Objectives

### Primary Objectives
- Identify workforce career progression patterns
- Detect promotion-stalled employees
- Build workforce segmentation using clustering
- Develop promotion gap risk scoring

### Secondary Objectives
- Identify retention opportunities before attrition
- Analyze managerial impact on employee growth
- Build an interactive HR analytics dashboard
- Support evidence-driven workforce planning

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core analysis pipeline |
| Pandas / NumPy | Data preprocessing & feature engineering |
| Matplotlib / Seaborn | Statistical visualizations |
| Plotly | Interactive dashboard charts |
| Scikit-learn | K-Means & Hierarchical Clustering |
| Streamlit | Interactive HR analytics dashboard |
| MySQL | Data storage & analytical querying |
| Excel | Data validation & reporting |

---

## 📁 Project Structure

```bash
Career_Progression/
│
├── assets/                         # Logos & branding assets
├── data/
│   ├── raw_data.xlsx              # Original HR dataset
│   └── cleaned_data.csv           # Feature-engineered dataset
│
├── models/
│   └── clustering_model.pkl       # Trained K-Means model
│
├── report/
│   ├── research_paper.docx
│   └── plots/                     # EDA & clustering visualizations
│
├── sql/
│   └── schema.sql                 # MySQL schema & analytical views
│
├── app.py                         # Streamlit dashboard
├── eda_clustering.py              # End-to-end analysis pipeline
├── requirements.txt
└── README.md
```

---

## 📊 Dataset Overview

| Attribute | Description |
|-----------|-------------|
| `YearsSinceLastPromotion` | Promotion stagnation signal |
| `YearsInCurrentRole` | Role lock-in indicator |
| `TrainingTimesLastYear` | Employee learning participation |
| `YearsWithCurrManager` | Managerial continuity |
| `JobSatisfaction` | Workforce engagement indicator |
| `Attrition` | Employee retention outcome |
| `MonthlyIncome` | Compensation analysis |
| `Department` | Organizational segmentation |
| `JobRole` | Workforce role analysis |

### Dataset Size
- 👥 **1,470 Employees**
- 📊 **31 Base Features**
- ⚙️ **50+ Engineered Features**

---

## ⚙️ Feature Engineering

Derived workforce intelligence indicators:

| Feature | Formula |
|---------|---------|
| `Promotion_Gap_Ratio` | YearsSinceLastPromotion / YearsAtCompany |
| `Role_Stagnation_Index` | YearsInCurrentRole / YearsAtCompany |
| `Training_Intensity_Score` | TrainingTimesLastYear / YearsAtCompany |
| `Manager_Stability_Indicator` | YearsWithCurrManager / YearsAtCompany |

These features quantify workforce growth dynamics and career stagnation severity.

---

## 🔬 Machine Learning Methodology

### K-Means Clustering (K = 5)

Employees were segmented into five workforce progression profiles:

| Cluster | Interpretation |
|---------|----------------|
| 🟢 Fast-Track Performers | Rapid growth & low promotion gap |
| 🔵 Early-Career Explorers | New employees with high learning activity |
| ⚪ Stable Contributors | Balanced progression & low risk |
| 🟠 Promotion-Stalled | Delayed promotions & stagnation signals |
| 🔴 High-Risk Stagnation | Severe career stagnation & retention vulnerability |

### Validation Technique
- Hierarchical Clustering
- Silhouette Score Analysis
- Elbow Method Optimization

---

## 📈 Key Findings

| KPI | Result |
|-----|--------|
| 📉 Attrition Rate | 16.1% |
| ⚠️ High-Risk Employees | 291 |
| 💡 Retention Opportunities | 513 Employees |
| 📅 Promotion Gap Threshold | > 3 Years = Elevated Risk |
| 📚 Low Training Participation | Strong stagnation correlation |
| 👔 Manager Stability Impact | Long continuity increases stagnation |

### Major Insights

- Employees with prolonged promotion gaps exhibit significantly lower engagement levels.
- High-risk stagnation clusters demonstrate elevated retention vulnerability.
- Limited training participation strongly correlates with career stagnation.
- Certain managerial structures contribute to delayed workforce progression.

---

## 📊 Streamlit Dashboard Modules

### 🔹 Career Path Clustering Dashboard
- Cluster distribution
- Workforce segmentation
- Career progression profiles

### 🔹 Promotion Gap Monitor
- High-gap employee detection
- Role-level stagnation insights
- Promotion risk heatmaps

### 🔹 Retention Opportunity Panel
- Employees requiring intervention
- Suggested HR actions
- Workforce engagement monitoring

### 🔹 Managerial Insights Dashboard
- Manager tenure vs career growth
- Team stagnation analysis
- Leadership impact evaluation

### 🔹 Employee Explorer
- Workforce search & filtering
- Career trajectory analysis
- Dynamic KPI monitoring

---

## 🎛️ Dashboard Features

### Interactive Filters
- Department selector
- Job role selector
- Career cluster filter
- Risk category filter
- Promotion gap slider

### Visualization Features
- KPI cards
- Heatmaps
- Radar charts
- Cluster distribution charts
- Scatter plots
- Department-wise analysis

---

## 🚀 How to Run Locally

### 1. Clone Repository

```bash
git clone https://github.com/Sonali025/Career-Progression-and-Promotion-Gap-Analysis.git
cd Career-Progression-and-Promotion-Gap-Analysis
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Analysis Pipeline

```bash
python eda_clustering.py
```

### 4. Launch Streamlit Dashboard

```bash
streamlit run app.py
```

---

## 🗄️ MySQL Setup

```sql
CREATE DATABASE hr_analytics_db;

SOURCE sql/schema.sql;

LOAD DATA INFILE 'data/cleaned_data.csv'
INTO TABLE employee_career_data
FIELDS TERMINATED BY ','
IGNORE 1 ROWS;
```

---

## 📄 Research Publication

The findings of this project are documented in a full academic research paper following IEEE / Springer / Elsevier publication standards.

| Item | Link |
|------|------|
| 📖 Research Paper | https://doi.org/10.6084/m9.figshare.32212713 |
| 🌐 Streamlit Dashboard | https://career-progression-and-promotion-gap-analysis.streamlit.app |

---

## 💡 Business Recommendations

1. 🚀 Implement promotion review systems for stagnating employees
2. 📚 Increase targeted training participation
3. 🔄 Enable internal role mobility programs
4. 👔 Monitor long-term managerial continuity
5. 📊 Deploy workforce intelligence dashboards for HR leadership
6. 💡 Use proactive retention planning instead of reactive attrition handling

---

## 📁 Deliverables

- [x] HR analytics pipeline
- [x] Feature engineering framework
- [x] K-Means clustering model
- [x] Promotion risk scoring system
- [x] Streamlit dashboard
- [x] MySQL analytical schema
- [x] Research paper publication
- [x] Workforce intelligence visualizations

---

## 👩‍💻 Author

**Sonali Sagar**  
Data Analytics Intern @ Unified Mentor

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?logo=linkedin)](https://www.linkedin.com/)
[![GitHub](https://img.shields.io/badge/GitHub-Sonali025-black?logo=github)](https://github.com/Sonali025)

---

## 📄 License

This project is licensed under the **MIT License**.

---

<div align="center">

### 🔵 Career Intelligence for Proactive Workforce Retention

Built with Python, Machine Learning & Streamlit  
Palo Alto Networks HR Analytics Project · 2025

</div>