# =============================================================================
# CAREER PROGRESSION & PROMOTION GAP ANALYSIS — PALO ALTO NETWORKS
# Author: Data Analytics Project
# Description: End-to-end EDA, Feature Engineering, Clustering, Risk Scoring
# =============================================================================

# ─── 1. IMPORTS ───────────────────────────────────────────────────────────────
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
import pickle
import os

from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from scipy.cluster.hierarchy import dendrogram, linkage, fcluster
from scipy.stats import zscore

warnings.filterwarnings("ignore")

# Brand Colors — Palo Alto Networks Theme
DARK_BLUE  = "#0B3D91"
CYBER_GRAY = "#2E2E2E"
LIGHT_GRAY = "#F5F5F5"
ACCENT_GREEN = "#00A86B"
ORANGE     = "#FA4616"

print("=" * 65)
print("  CAREER PROGRESSION & PROMOTION GAP ANALYSIS")
print("  Palo Alto Networks — HR Analytics Project")
print("=" * 65)


# ─── 2. DATA INGESTION ────────────────────────────────────────────────────────
print("\n[STEP 1] Loading Dataset...")

# Change this path when running locally:
DATA_PATH = "data/raw_data.xlsx"
df = pd.read_excel(DATA_PATH)

print(f"  ✅ Dataset loaded: {df.shape[0]} rows × {df.shape[1]} columns")


# ─── 3. DATA QUALITY REPORT ──────────────────────────────────────────────────
print("\n[STEP 2] Data Quality Report")
print("-" * 45)

missing = df.isnull().sum()
duplicates = df.duplicated().sum()

print(f"  Total Rows       : {len(df)}")
print(f"  Total Columns    : {len(df.columns)}")
print(f"  Missing Values   : {missing.sum()}")
print(f"  Duplicate Records: {duplicates}")
print(f"  Attrition Rate   : {df['Attrition'].mean()*100:.1f}%")
print(f"  Departments      : {df['Department'].nunique()}")
print(f"  Job Roles        : {df['JobRole'].nunique()}")

# Data types summary
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
categ_cols   = df.select_dtypes(include=['object', 'string']).columns.tolist()
print(f"\n  Numeric Columns  : {len(numeric_cols)}")
print(f"  Categorical Cols : {len(categ_cols)}")
print(f"  Categorical Cols : {categ_cols}")

# ─── 4. DATA CLEANING ─────────────────────────────────────────────────────────
print("\n[STEP 3] Data Cleaning...")

df_clean = df.copy()

# Encode categorical columns for ML use
label_encoders = {}
for col in categ_cols:
    le = LabelEncoder()
    df_clean[col + "_enc"] = le.fit_transform(df_clean[col])
    label_encoders[col] = le

# IQR Outlier Detection (non-destructive — we flag, not drop)
def flag_outliers_iqr(series):
    Q1, Q3 = series.quantile(0.25), series.quantile(0.75)
    IQR = Q3 - Q1
    lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
    return ((series < lower) | (series > upper)).sum()

outlier_report = {col: flag_outliers_iqr(df_clean[col])
                  for col in numeric_cols}
outlier_df = pd.DataFrame.from_dict(outlier_report, orient='index',
                                    columns=['Outlier Count'])
outlier_df = outlier_df[outlier_df['Outlier Count'] > 0]
print(f"\n  Columns with outliers (IQR method):")
print(outlier_df.to_string())

print("  ✅ Data cleaned successfully.")


# ─── 5. FEATURE ENGINEERING ──────────────────────────────────────────────────
print("\n[STEP 4] Feature Engineering — Creating Career Metrics...")

# Avoid division by zero
yac = df_clean['YearsAtCompany'].replace(0, 0.5)

# Core Metrics
df_clean['Promotion_Gap_Ratio']       = df_clean['YearsSinceLastPromotion'] / yac
df_clean['Role_Stagnation_Index']     = df_clean['YearsInCurrentRole'] / yac
df_clean['Training_Intensity_Score']  = df_clean['TrainingTimesLastYear'] / yac
df_clean['Manager_Stability_Indicator'] = df_clean['YearsWithCurrManager'] / yac

# Clip all ratios to [0, 1]
ratio_cols = ['Promotion_Gap_Ratio', 'Role_Stagnation_Index',
              'Training_Intensity_Score', 'Manager_Stability_Indicator']
for col in ratio_cols:
    df_clean[col] = df_clean[col].clip(0, 1)

print("  ✅ Feature engineering complete.")
print(f"     New features: {ratio_cols}")


# ─── 6. EXPLORATORY DATA ANALYSIS ───────────────────────────────────────────
print("\n[STEP 5] Running EDA — Generating Visualizations...")

os.makedirs("report/plots", exist_ok=True)

# ── 6a. UNIVARIATE ANALYSIS ─────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Univariate Analysis — Age | Monthly Income | Years at Company",
             fontsize=14, fontweight='bold', color=DARK_BLUE)

for ax, col, color in zip(axes,
        ['Age', 'MonthlyIncome', 'YearsAtCompany'],
        [DARK_BLUE, ACCENT_GREEN, ORANGE]):
    ax.hist(df_clean[col], bins=25, color=color, alpha=0.8, edgecolor='white')
    ax.set_title(col, fontsize=11, color=CYBER_GRAY)
    ax.set_facecolor(LIGHT_GRAY)
    ax.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig("report/plots/01_univariate.png", dpi=150, bbox_inches='tight')
plt.close()

# ── 6b. ATTRITION vs PROMOTION GAP ────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Attrition vs Promotion Gap & Role Stagnation",
             fontsize=13, fontweight='bold', color=DARK_BLUE)

attrition_labels = {0: 'Stayed', 1: 'Left'}
df_clean['Attrition_Label'] = df_clean['Attrition'].map(attrition_labels)

sns.boxplot(data=df_clean, x='Attrition_Label', y='YearsSinceLastPromotion',
            palette=[ACCENT_GREEN, ORANGE], ax=axes[0])
axes[0].set_title("Years Since Last Promotion by Attrition", color=CYBER_GRAY)
axes[0].set_facecolor(LIGHT_GRAY)

sns.violinplot(data=df_clean, x='Attrition_Label', y='YearsInCurrentRole',
               palette=[DARK_BLUE, ORANGE], ax=axes[1])
axes[1].set_title("Years in Current Role by Attrition", color=CYBER_GRAY)
axes[1].set_facecolor(LIGHT_GRAY)

plt.tight_layout()
plt.savefig("report/plots/02_attrition_analysis.png", dpi=150, bbox_inches='tight')
plt.close()

# ── 6c. DEPARTMENT vs TRAINING ────────────────────────────────────────
dept_train = df_clean.groupby('Department')['TrainingTimesLastYear'].mean().reset_index()

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.barh(dept_train['Department'], dept_train['TrainingTimesLastYear'],
               color=[DARK_BLUE, ACCENT_GREEN, ORANGE], edgecolor='white')
ax.set_title("Average Training Times by Department",
             fontsize=13, fontweight='bold', color=DARK_BLUE)
ax.set_facecolor(LIGHT_GRAY)
ax.grid(axis='x', linestyle='--', alpha=0.4)
for bar, val in zip(bars, dept_train['TrainingTimesLastYear']):
    ax.text(bar.get_width() + 0.02, bar.get_y() + bar.get_height()/2,
            f"{val:.2f}", va='center', fontsize=10)
plt.tight_layout()
plt.savefig("report/plots/03_dept_training.png", dpi=150, bbox_inches='tight')
plt.close()

# ── 6d. CORRELATION HEATMAP ───────────────────────────────────────────
corr_cols = ['Age', 'MonthlyIncome', 'YearsAtCompany', 'YearsInCurrentRole',
             'YearsSinceLastPromotion', 'TrainingTimesLastYear',
             'YearsWithCurrManager', 'PerformanceRating', 'JobSatisfaction',
             'Promotion_Gap_Ratio', 'Role_Stagnation_Index',
             'Training_Intensity_Score', 'Manager_Stability_Indicator', 'Attrition']

corr_matrix = df_clean[corr_cols].corr()

fig, ax = plt.subplots(figsize=(14, 10))
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="RdYlBu_r",
            center=0, ax=ax, linewidths=0.5, annot_kws={'size': 8})
ax.set_title("Correlation Matrix — Career Progression Features",
             fontsize=13, fontweight='bold', color=DARK_BLUE)
plt.tight_layout()
plt.savefig("report/plots/04_correlation_heatmap.png", dpi=150, bbox_inches='tight')
plt.close()

# ── 6e. JOB ROLE vs YEARS SINCE LAST PROMOTION ───────────────────────
fig, ax = plt.subplots(figsize=(14, 6))
role_promo = df_clean.groupby('JobRole')['YearsSinceLastPromotion'].mean().sort_values(ascending=False)
bars = ax.bar(role_promo.index, role_promo.values,
              color=[DARK_BLUE if v > role_promo.mean() else ACCENT_GREEN
                     for v in role_promo.values],
              edgecolor='white', linewidth=0.8)
ax.set_title("Avg Years Since Last Promotion by Job Role",
             fontsize=13, fontweight='bold', color=DARK_BLUE)
ax.set_xticklabels(role_promo.index, rotation=30, ha='right', fontsize=9)
ax.set_facecolor(LIGHT_GRAY)
ax.axhline(role_promo.mean(), color=ORANGE, linestyle='--', label=f'Mean: {role_promo.mean():.1f}y')
ax.legend()
ax.grid(axis='y', linestyle='--', alpha=0.4)
plt.tight_layout()
plt.savefig("report/plots/05_role_promotion_gap.png", dpi=150, bbox_inches='tight')
plt.close()

print("  ✅ EDA plots saved to report/plots/")


# ─── 7. K-MEANS CLUSTERING ──────────────────────────────────────────────────
print("\n[STEP 6] K-Means Clustering...")

cluster_features = ['Promotion_Gap_Ratio', 'Role_Stagnation_Index',
                    'Training_Intensity_Score', 'Manager_Stability_Indicator',
                    'YearsAtCompany', 'MonthlyIncome', 'PerformanceRating',
                    'JobSatisfaction']

X = df_clean[cluster_features].copy()
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Elbow Method
inertias, sil_scores = [], []
K_range = range(2, 9)

for k in K_range:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X_scaled)
    inertias.append(km.inertia_)
    sil_scores.append(silhouette_score(X_scaled, labels))

# Plot Elbow
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
axes[0].plot(K_range, inertias, 'o-', color=DARK_BLUE, linewidth=2, markersize=8)
axes[0].set_title("Elbow Method — Optimal K", color=CYBER_GRAY, fontsize=12)
axes[0].set_xlabel("Number of Clusters (K)")
axes[0].set_ylabel("Inertia")
axes[0].set_facecolor(LIGHT_GRAY)
axes[0].grid(linestyle='--', alpha=0.5)

axes[1].plot(K_range, sil_scores, 's-', color=ACCENT_GREEN, linewidth=2, markersize=8)
axes[1].set_title("Silhouette Score vs K", color=CYBER_GRAY, fontsize=12)
axes[1].set_xlabel("Number of Clusters (K)")
axes[1].set_ylabel("Silhouette Score")
axes[1].set_facecolor(LIGHT_GRAY)
axes[1].grid(linestyle='--', alpha=0.5)

plt.suptitle("K-Means Cluster Optimization", fontsize=13, fontweight='bold', color=DARK_BLUE)
plt.tight_layout()
plt.savefig("report/plots/06_kmeans_elbow.png", dpi=150, bbox_inches='tight')
plt.close()

# Optimal K = 5 (based on elbow + silhouette)
OPTIMAL_K = 5
kmeans = KMeans(n_clusters=OPTIMAL_K, random_state=42, n_init=10)
df_clean['Cluster'] = kmeans.fit_predict(X_scaled)
print(f"  ✅ K-Means applied with K={OPTIMAL_K}")
print(f"     Silhouette Score: {silhouette_score(X_scaled, df_clean['Cluster']):.3f}")

# Save model
with open("models/clustering_model.pkl", "wb") as f:
    pickle.dump({'kmeans': kmeans, 'scaler': scaler,
                 'features': cluster_features}, f)
print("  ✅ Clustering model saved to models/clustering_model.pkl")


# ─── 8. CLUSTER INTERPRETATION & LABELING ───────────────────────────────────
print("\n[STEP 7] Cluster Interpretation...")

cluster_summary = df_clean.groupby('Cluster')[
    cluster_features + ['Attrition']
].mean().round(3)

print("\nCluster Profiles:")
print(cluster_summary.to_string())

# Assign meaningful labels based on profiles
cluster_labels = {
    0: "Promotion-Stalled",
    1: "Fast-Track Performers",
    2: "Stable Contributors",
    3: "Early-Career Explorers",
    4: "High-Risk Stagnation"
}

# Map: sort clusters by Promotion_Gap_Ratio + Role_Stagnation_Index
rank_col = cluster_summary['Promotion_Gap_Ratio'] + cluster_summary['Role_Stagnation_Index']
sorted_clusters = rank_col.sort_values().index.tolist()

label_map = {}
label_list = ["Fast-Track Performers", "Early-Career Explorers",
              "Stable Contributors", "Promotion-Stalled", "High-Risk Stagnation"]

for i, cluster_id in enumerate(sorted_clusters):
    label_map[cluster_id] = label_list[i]

df_clean['Career_Cluster'] = df_clean['Cluster'].map(label_map)

cluster_counts = df_clean['Career_Cluster'].value_counts()
print("\nCluster Distribution:")
for name, count in cluster_counts.items():
    print(f"  {name:28s}: {count:4d} employees ({count/len(df_clean)*100:.1f}%)")

# Cluster Visualization
fig, axes = plt.subplots(1, 2, figsize=(15, 6))

# Pie chart
colors = [DARK_BLUE, ACCENT_GREEN, ORANGE, '#9B59B6', CYBER_GRAY]
axes[0].pie(cluster_counts.values, labels=cluster_counts.index,
            autopct='%1.1f%%', colors=colors, startangle=140,
            textprops={'fontsize': 9})
axes[0].set_title("Career Cluster Distribution", fontsize=12,
                  fontweight='bold', color=DARK_BLUE)

# Bar by department
dept_cluster = df_clean.groupby(['Department', 'Career_Cluster']).size().unstack(fill_value=0)
dept_cluster.plot(kind='bar', ax=axes[1], color=colors[:len(dept_cluster.columns)],
                  edgecolor='white')
axes[1].set_title("Cluster Distribution by Department", fontsize=12,
                  fontweight='bold', color=DARK_BLUE)
axes[1].set_xticklabels(dept_cluster.index, rotation=20, ha='right')
axes[1].set_facecolor(LIGHT_GRAY)
axes[1].legend(fontsize=7, loc='upper right')
axes[1].grid(axis='y', linestyle='--', alpha=0.4)

plt.tight_layout()
plt.savefig("report/plots/07_cluster_distribution.png", dpi=150, bbox_inches='tight')
plt.close()


# ─── 9. PROMOTION GAP RISK SCORING ──────────────────────────────────────────
print("\n[STEP 8] Building Promotion Gap Risk Score...")

def compute_risk_score(row):
    """
    Composite risk score (0–100) based on:
    - Promotion Gap Ratio  (40%)
    - Role Stagnation      (30%)
    - Cluster Risk         (20%)
    - Training Inverse     (10%)
    """
    cluster_risk = {
        "High-Risk Stagnation": 1.0,
        "Promotion-Stalled":    0.75,
        "Stable Contributors":  0.5,
        "Early-Career Explorers": 0.3,
        "Fast-Track Performers":  0.1
    }

    score = (
        row['Promotion_Gap_Ratio']     * 40 +
        row['Role_Stagnation_Index']   * 30 +
        cluster_risk.get(row['Career_Cluster'], 0.5) * 20 +
        (1 - row['Training_Intensity_Score']) * 10
    )
    return round(min(score, 100), 2)

df_clean['Promotion_Gap_Risk_Score'] = df_clean.apply(compute_risk_score, axis=1)

def risk_category(score):
    if score >= 65:   return "High Risk"
    elif score >= 40: return "Medium Risk"
    else:             return "Low Risk"

df_clean['Risk_Category'] = df_clean['Promotion_Gap_Risk_Score'].apply(risk_category)

print("  Risk Score Distribution:")
print(df_clean['Risk_Category'].value_counts().to_string())


# ─── 10. RETENTION OPPORTUNITY INDEX ────────────────────────────────────────
print("\n[STEP 9] Retention Opportunity Index...")

# High-value employees NOT leaving but showing stagnation signals
df_clean['Retention_Opportunity'] = (
    (df_clean['Attrition'] == 0) &
    (df_clean['Risk_Category'].isin(['High Risk', 'Medium Risk'])) &
    (df_clean['JobSatisfaction'] >= 2)
).astype(int)

retention_count = df_clean['Retention_Opportunity'].sum()
print(f"  ✅ Employees at retention opportunity: {retention_count}")
print(f"     ({retention_count/len(df_clean)*100:.1f}% of workforce)")


# ─── 11. KPI DEVELOPMENT ─────────────────────────────────────────────────────
print("\n[STEP 10] KPI Development...")

df_clean['Training_Need_Indicator'] = (df_clean['TrainingTimesLastYear'] < 2).astype(int)
df_clean['Manager_Stability_Impact'] = pd.cut(
    df_clean['Manager_Stability_Indicator'],
    bins=[0, 0.33, 0.66, 1.01],
    labels=['Low', 'Medium', 'High']
)

kpi_cols = ['Career_Cluster', 'Promotion_Gap_Risk_Score', 'Risk_Category',
            'Retention_Opportunity', 'Training_Need_Indicator',
            'Manager_Stability_Impact']

print(f"  ✅ KPI columns created: {kpi_cols}")


# ─── 12. SAVE CLEANED DATASET ────────────────────────────────────────────────
print("\n[STEP 11] Saving Cleaned Dataset...")

df_clean.to_csv("data/cleaned_data.csv", index=False)
print("  ✅ Saved: data/cleaned_data.csv")
print(f"     Final shape: {df_clean.shape[0]} rows × {df_clean.shape[1]} columns")


# ─── 13. HIERARCHICAL CLUSTERING (Validation) ───────────────────────────────
print("\n[STEP 12] Hierarchical Clustering (Validation)...")

# Use a sample for dendrogram (large datasets make it unreadable)
sample_idx = np.random.choice(len(X_scaled), size=150, replace=False)
X_sample = X_scaled[sample_idx]

linked = linkage(X_sample, method='ward')

fig, ax = plt.subplots(figsize=(16, 6))
dendrogram(linked, ax=ax, color_threshold=10, leaf_rotation=90,
           above_threshold_color=CYBER_GRAY)
ax.set_title("Hierarchical Clustering Dendrogram (Sample N=150)",
             fontsize=13, fontweight='bold', color=DARK_BLUE)
ax.set_xlabel("Employee Index", fontsize=10)
ax.set_ylabel("Ward Distance", fontsize=10)
ax.set_facecolor(LIGHT_GRAY)
plt.tight_layout()
plt.savefig("report/plots/08_dendrogram.png", dpi=150, bbox_inches='tight')
plt.close()

hier_labels = fcluster(linked, OPTIMAL_K, criterion='maxclust')
print(f"  ✅ Hierarchical clustering done. {OPTIMAL_K} clusters identified.")


# ─── 14. SUMMARY REPORT ──────────────────────────────────────────────────────
print("\n" + "=" * 65)
print("  PROJECT ANALYSIS COMPLETE")
print("=" * 65)

print(f"""
📊 Dataset Summary
   ├── Total Employees  : {len(df_clean):,}
   ├── Attrition Rate   : {df_clean['Attrition'].mean()*100:.1f}%
   └── Departments      : {df_clean['Department'].nunique()}

🎯 Career Clusters Identified
   ├── Fast-Track Performers    : {(df_clean['Career_Cluster']=='Fast-Track Performers').sum()}
   ├── Early-Career Explorers   : {(df_clean['Career_Cluster']=='Early-Career Explorers').sum()}
   ├── Stable Contributors      : {(df_clean['Career_Cluster']=='Stable Contributors').sum()}
   ├── Promotion-Stalled        : {(df_clean['Career_Cluster']=='Promotion-Stalled').sum()}
   └── High-Risk Stagnation     : {(df_clean['Career_Cluster']=='High-Risk Stagnation').sum()}

⚠️  Risk Distribution
   ├── High Risk   : {(df_clean['Risk_Category']=='High Risk').sum()}
   ├── Medium Risk : {(df_clean['Risk_Category']=='Medium Risk').sum()}
   └── Low Risk    : {(df_clean['Risk_Category']=='Low Risk').sum()}

💡 Retention Opportunities  : {retention_count}
📁 Plots saved in           : report/plots/
📁 Cleaned data             : data/cleaned_data.csv
📁 Model saved              : models/clustering_model.pkl
""")