# =============================================================================
# STREAMLIT DASHBOARD — CAREER PROGRESSION & PROMOTION GAP ANALYSIS
# Palo Alto Networks — HR Analytics Project
# =============================================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pickle
import os

import base64

def load_logo():
    with open("assets/logo.webp", "rb") as f:
        return base64.b64encode(f.read()).decode()

logo_base64 = load_logo()

import base64

def load_um_logo():
    with open("assets/Unified_Mentor.png", "rb") as f:
        return base64.b64encode(f.read()).decode()

um_logo = load_um_logo()

# ─── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Career Progression | Palo Alto Networks",
    page_icon="🔵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── BRAND COLORS ─────────────────────────────────────────────────────────────
DARK_BLUE    = "#0B3D91"
CYBER_GRAY   = "#2E2E2E"
LIGHT_GRAY   = "#F5F5F5"
ACCENT_GREEN = "#00A86B"
ORANGE       = "#FA4616"
PURPLE       = "#9B59B6"

CLUSTER_COLORS = {
    "Fast-Track Performers":  ACCENT_GREEN,
    "Early-Career Explorers": "#3498DB",
    "Stable Contributors":    DARK_BLUE,
    "Promotion-Stalled":      ORANGE,
    "High-Risk Stagnation":   "#E74C3C",
}

RISK_COLORS = {
    "Low Risk":    ACCENT_GREEN,
    "Medium Risk": ORANGE,
    "High Risk":   "#E74C3C",
}

# ─── CUSTOM CSS ───────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
    /* Main background */
    .stApp {{ background-color: #F8F9FA; }}
 /* Sidebar background */
[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, {DARK_BLUE} 0%, {CYBER_GRAY} 100%);
    color: white;
}}

/* Labels */
[data-testid="stSidebar"] label {{
    color: #CFD8E3 !important;
}}

/* 🔥 FIX: Dropdown selected value visible */
[data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] {{
    color: black !important;
    background-color: white !important;
    border-radius: 8px;
}}

/* Dropdown text */
[data-testid="stSidebar"] .stSelectbox span {{
    color: black !important;
}}
    /* Header */
    .main-header {{
        background: linear-gradient(135deg, {DARK_BLUE} 0%, #1565C0 100%);
        padding: 22px 30px;
        border-radius: 10px;
        margin-bottom: 20px;
        color: white;
    }}
    .main-header h1 {{ color: white; margin: 0; font-size: 1.8rem; }}
    .main-header p  {{ color: #CFD8E3; margin: 5px 0 0 0; font-size: 0.95rem; }}

    /* KPI Cards */
    .kpi-card {{
        background: white;
        border-radius: 10px;
        padding: 18px 22px;
        text-align: center;
        border-left: 5px solid {DARK_BLUE};
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }}
    .kpi-value {{ font-size: 2.1rem; font-weight: 700; color: {DARK_BLUE}; }}
    .kpi-label {{ font-size: 0.82rem; color: {CYBER_GRAY}; margin-top: 4px; }}

    .kpi-green  {{ border-left-color: {ACCENT_GREEN}; }}
    .kpi-green .kpi-value  {{ color: {ACCENT_GREEN}; }}
    .kpi-orange {{ border-left-color: {ORANGE}; }}
    .kpi-orange .kpi-value {{ color: {ORANGE}; }}
    .kpi-red    {{ border-left-color: #E74C3C; }}
    .kpi-red .kpi-value    {{ color: #E74C3C; }}

    /* Section header */
    .section-header {{
        background: white;
        border-radius: 8px;
        padding: 10px 18px;
        border-left: 4px solid {DARK_BLUE};
        margin: 18px 0 12px 0;
        font-weight: 600;
        font-size: 1.05rem;
        color: {DARK_BLUE};
    }}

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {{ gap: 6px; }}
    .stTabs [data-baseweb="tab"] {{
        background: #E8EEF4;
        border-radius: 8px 8px 0 0;
        padding: 8px 18px;
        font-weight: 500;
    }}
    .stTabs [aria-selected="true"] {{
        background: {DARK_BLUE} !important;
        color: white !important;
    }}

    /* Table */
    .dataframe {{ border: none !important; }}

    /* Footer */
    .footer {{
        text-align: center;
        color: #888;
        font-size: 0.78rem;
        margin-top: 40px;
        padding-top: 12px;
        border-top: 1px solid #ddd;
    }}
</style>
""", unsafe_allow_html=True)


# ─── DATA LOADER ──────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    """Load cleaned dataset (or run analysis if not found)."""
    clean_path = "data/cleaned_data.csv"
    raw_path   = "data/raw_data.xlsx"

    if os.path.exists(clean_path):
        return pd.read_csv(clean_path)

    # Run pipeline on-the-fly if cleaned file not found
    import subprocess
    subprocess.run(["python3", "eda_clustering.py"], check=True)
    return pd.read_csv(clean_path)

df_full = load_data()


# ─── SIDEBAR FILTERS ──────────────────────────────────────────────────────────
import streamlit.components.v1 as components

with st.sidebar:
    components.html(f"""
    <div style="
        padding:5px 10px 5px 10px;   /* 🔥 reduced top/bottom gap */
        text-align:center;
    ">

        <img src="data:image/webp;base64,{logo_base64}" 
             style="width:200px; display:block; margin:0 auto 5px auto;" />

    </div>
    """, height=110)
 
    st.markdown("### 🎛️ Filters", unsafe_allow_html=True)
    st.markdown("<div style='margin-top:-10px'></div>", unsafe_allow_html=True)

    # Department filter
    all_depts = ["All Departments"] + sorted(df_full['Department'].unique().tolist())
    dept_sel = st.selectbox("🏢 Department", all_depts)

    # Job Role filter
    if dept_sel != "All Departments":
     roles_filtered = df_full[df_full['Department'] == dept_sel]['JobRole'].unique()
    else:
     roles_filtered = df_full['JobRole'].unique()
    all_roles = ["All Roles"] + sorted(roles_filtered.tolist())

    role_sel = st.selectbox("💼 Job Role", all_roles)
    # Cluster filter
    all_clusters = ["All Clusters"] + sorted(df_full['Career_Cluster'].unique().tolist())
    cluster_sel = st.multiselect("📊 Career Cluster", all_clusters[1:],
                                 default=all_clusters[1:])

    # Risk filter
    risk_sel = st.multiselect("⚠️ Risk Category",
                               ["Low Risk", "Medium Risk", "High Risk"],
                               default=["Low Risk", "Medium Risk", "High Risk"])

    # Promotion Gap slider
    max_gap = int(df_full['YearsSinceLastPromotion'].max())
    gap_range = st.slider("📅 Promotion Gap (years)", 0, max_gap, (0, max_gap))

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.78rem; color:#9AABB8; text-align:center'>
        Career Progression Analysis
    </div>
    """, unsafe_allow_html=True)


# ─── APPLY FILTERS ────────────────────────────────────────────────────────────
df = df_full.copy()

if dept_sel != "All Departments":
    df = df[df['Department'] == dept_sel]

if role_sel != "All Roles":
    df = df[df['JobRole'] == role_sel]

if cluster_sel:
    df = df[df['Career_Cluster'].isin(cluster_sel)]

if risk_sel:
    df = df[df['Risk_Category'].isin(risk_sel)]

df = df[(df['YearsSinceLastPromotion'] >= gap_range[0]) &
        (df['YearsSinceLastPromotion'] <= gap_range[1])]


# ─── HEADER ───────────────────────────────────────────────────────────────────
import streamlit.components.v1 as components

components.html(f"""
<div style="
    background: linear-gradient(135deg, #0B3D91 0%, #1565C0 100%);
    padding: 22px 30px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    gap: 20px;
">

    <!-- ✅ Bigger clean logo (no box) -->
    <img src="data:image/png;base64,{um_logo}" 
         style="
            width:90px;
            height:90px;
            object-fit:contain;
         " />

    <!-- ✅ Title with SAME styling as before -->
    <div style="
        color:white;
        font-size:28px;
        font-weight:700;
        line-height:1.3;
        font-family: 'Segoe UI', sans-serif;
    ">
        Career Progression and Promotion Gap Analysis for Retention Optimization at Palo Alto Networks
    </div>

</div>
""", height=140)

# ─── KPI CARDS ────────────────────────────────────────────────────────────────
total = len(df)
attrition_rate = df['Attrition'].mean() * 100
high_risk_count = (df['Risk_Category'] == 'High Risk').sum()
retention_opps  = df['Retention_Opportunity'].sum()
avg_gap = df['YearsSinceLastPromotion'].mean()

c1, c2, c3, c4, c5 = st.columns(5)

with c1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{total:,}</div>
        <div class="kpi-label">👥 Total Employees</div>
    </div>""", unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="kpi-card kpi-orange">
        <div class="kpi-value">{attrition_rate:.1f}%</div>
        <div class="kpi-label">📉 Attrition Rate</div>
    </div>""", unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="kpi-card kpi-red">
        <div class="kpi-value">{high_risk_count:,}</div>
        <div class="kpi-label">⚠️ High Risk Employees</div>
    </div>""", unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="kpi-card kpi-green">
        <div class="kpi-value">{retention_opps:,}</div>
        <div class="kpi-label">💡 Retention Opportunities</div>
    </div>""", unsafe_allow_html=True)

with c5:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{avg_gap:.1f}y</div>
        <div class="kpi-label">📅 Avg Promotion Gap</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


# ─── TABS ─────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Career Clusters",
    "⚠️ Promotion Gap Monitor",
    "💡 Retention Opportunities",
    "👔 Managerial Insights",
    "🔍 Employee Explorer"
])


# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 — CAREER CLUSTERING DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown('<div class="section-header">🎯 Career Cluster Distribution</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1.5])

    with col1:
        cluster_counts = df['Career_Cluster'].value_counts().reset_index()
        cluster_counts.columns = ['Cluster', 'Count']

        fig_pie = px.pie(
            cluster_counts, values='Count', names='Cluster',
            color='Cluster',
            color_discrete_map=CLUSTER_COLORS,
            hole=0.45,
        )
        fig_pie.update_layout(
            title="Employee Segmentation by Career Stage",
            legend=dict(orientation='v', font_size=11),
            height=380,
            margin=dict(t=50, b=10, l=10, r=10)
        )
        fig_pie.update_traces(textposition='outside',
                              textinfo='percent+label',
                              textfont_size=10)
        st.plotly_chart(fig_pie, use_container_width=True)

    with col2:
        # Cluster profile radar chart
        radar_cols = ['Promotion_Gap_Ratio', 'Role_Stagnation_Index',
                      'Training_Intensity_Score', 'Manager_Stability_Indicator',
                      'JobSatisfaction']
        radar_labels = ['Promo Gap', 'Role Stagnation', 'Training',
                        'Mgr Stability', 'Job Satisfaction']

        radar_df = df.groupby('Career_Cluster')[radar_cols].mean()
        # Normalize JobSatisfaction to [0,1]
        radar_df['JobSatisfaction'] = (radar_df['JobSatisfaction'] - 1) / 3

        fig_radar = go.Figure()
        for cluster, row in radar_df.iterrows():
            values = row.tolist()
            fig_radar.add_trace(go.Scatterpolar(
                r=values + [values[0]],
                theta=radar_labels + [radar_labels[0]],
                fill='toself',
                name=cluster,
                line_color=CLUSTER_COLORS.get(cluster, DARK_BLUE),
                opacity=0.6,
            ))

        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
            title="Cluster Feature Profiles (Radar)",
            height=380,
            legend=dict(font_size=9),
            margin=dict(t=50, b=10, l=10, r=10)
        )
        st.plotly_chart(fig_radar, use_container_width=True)

    # Cluster by Department
    st.markdown('<div class="section-header">🏢 Clusters by Department</div>',
                unsafe_allow_html=True)

    dept_cluster = (df.groupby(['Department', 'Career_Cluster'])
                      .size().reset_index(name='Count'))

    fig_bar = px.bar(
        dept_cluster, x='Department', y='Count', color='Career_Cluster',
        color_discrete_map=CLUSTER_COLORS, barmode='stack',
        labels={'Count': 'Employee Count'},
        text='Count'
    )
    fig_bar.update_layout(height=350, legend_title="Career Cluster",
                          plot_bgcolor='white', paper_bgcolor='white',
                          margin=dict(t=20, b=40))
    fig_bar.update_traces(textposition='inside', textfont_size=10)
    st.plotly_chart(fig_bar, use_container_width=True)

    # Cluster average table
    st.markdown('<div class="section-header">📋 Cluster Profile Summary</div>',
                unsafe_allow_html=True)

    summary_cols = ['YearsSinceLastPromotion', 'YearsInCurrentRole',
                    'MonthlyIncome', 'TrainingTimesLastYear',
                    'Promotion_Gap_Risk_Score', 'Attrition']

    cluster_summary = (df.groupby('Career_Cluster')[summary_cols]
                         .mean().round(2).reset_index())
    cluster_summary.columns = ['Career Cluster', 'Avg Promo Gap (y)',
                                'Avg Role Years', 'Avg Monthly Income ($)',
                                'Avg Training/yr', 'Risk Score', 'Attrition Rate']
    cluster_summary['Attrition Rate'] = (cluster_summary['Attrition Rate']*100).round(1).astype(str) + '%'
    st.dataframe(cluster_summary, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 — PROMOTION GAP MONITOR
# ══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-header">⚠️ Risk Score Distribution</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        risk_counts = df['Risk_Category'].value_counts().reset_index()
        risk_counts.columns = ['Risk', 'Count']
        risk_order = ['High Risk', 'Medium Risk', 'Low Risk']
        risk_counts['Risk'] = pd.Categorical(risk_counts['Risk'],
                                              categories=risk_order, ordered=True)
        risk_counts = risk_counts.sort_values('Risk')

        fig_risk = px.bar(
            risk_counts, x='Risk', y='Count', color='Risk',
            color_discrete_map=RISK_COLORS,
            text='Count',
        )
        fig_risk.update_layout(title="Employees by Risk Category",
                               height=320, showlegend=False,
                               plot_bgcolor='white', paper_bgcolor='white')
        fig_risk.update_traces(textposition='outside')
        st.plotly_chart(fig_risk, use_container_width=True)

    with col2:
        # Risk by department
        dept_risk = (df.groupby(['Department', 'Risk_Category'])
                       .size().reset_index(name='Count'))

        fig_dept_risk = px.bar(
            dept_risk, x='Department', y='Count', color='Risk_Category',
            color_discrete_map=RISK_COLORS, barmode='group',
        )
        fig_dept_risk.update_layout(
            title="Risk Distribution by Department",
            height=320, plot_bgcolor='white', paper_bgcolor='white',
            legend_title="Risk"
        )
        st.plotly_chart(fig_dept_risk, use_container_width=True)

    # Promotion gap heatmap
    st.markdown('<div class="section-header">🌡️ Promotion Gap Heatmap — Department × Job Role</div>',
                unsafe_allow_html=True)

    heatmap_data = (df.pivot_table(
        values='YearsSinceLastPromotion',
        index='JobRole', columns='Department',
        aggfunc='mean'
    ).round(1))

    fig_heat = px.imshow(
        heatmap_data,
        color_continuous_scale=['#00A86B', '#FFEB3B', '#FA4616', '#E74C3C'],
        aspect='auto',
        text_auto=True,
    )
    fig_heat.update_layout(
        title="Avg Years Since Last Promotion (Department × Role)",
        coloraxis_colorbar_title="Avg Years",
        height=380, margin=dict(t=50, b=10)
    )
    st.plotly_chart(fig_heat, use_container_width=True)

    # Top 15 High-Risk Employees
    st.markdown('<div class="section-header">🔴 Top 15 High-Risk Stagnation Employees</div>',
                unsafe_allow_html=True)

    high_risk_df = (df[df['Risk_Category'] == 'High Risk']
                    [['Department', 'JobRole', 'Career_Cluster',
                      'YearsSinceLastPromotion', 'YearsInCurrentRole',
                      'MonthlyIncome', 'Promotion_Gap_Risk_Score']]
                    .sort_values('Promotion_Gap_Risk_Score', ascending=False)
                    .head(15).reset_index(drop=True))
    high_risk_df.index += 1
    st.dataframe(high_risk_df, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 — RETENTION OPPORTUNITIES
# ══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-header">💡 Retention Opportunity Panel</div>',
                unsafe_allow_html=True)

    ret_df = df[df['Retention_Opportunity'] == 1].copy()

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
        <div class="kpi-card kpi-green">
            <div class="kpi-value">{len(ret_df):,}</div>
            <div class="kpi-label">💡 Retention Opportunities</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        pct = len(ret_df) / len(df) * 100 if len(df) > 0 else 0
        st.markdown(f"""
        <div class="kpi-card kpi-orange">
            <div class="kpi-value">{pct:.1f}%</div>
            <div class="kpi-label">📊 % of Filtered Workforce</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        avg_score = ret_df['Promotion_Gap_Risk_Score'].mean() if len(ret_df) > 0 else 0
        st.markdown(f"""
        <div class="kpi-card kpi-red">
            <div class="kpi-value">{avg_score:.1f}</div>
            <div class="kpi-label">⚡ Avg Risk Score</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    with col1:
        # Retention opportunity by department
        ret_dept = ret_df['Department'].value_counts().reset_index()
        ret_dept.columns = ['Department', 'Count']
        fig_ret_dept = px.bar(
            ret_dept, x='Department', y='Count',
            color='Department',
            color_discrete_sequence=[DARK_BLUE, ACCENT_GREEN, ORANGE],
            text='Count', title="Retention Opportunities by Department"
        )
        fig_ret_dept.update_layout(height=320, showlegend=False,
                                   plot_bgcolor='white', paper_bgcolor='white')
        fig_ret_dept.update_traces(textposition='outside')
        st.plotly_chart(fig_ret_dept, use_container_width=True)

    with col2:
        # Scatter: Risk Score vs Job Satisfaction
        if len(ret_df) > 0:
            fig_scatter = px.scatter(
                ret_df,
                x='Promotion_Gap_Risk_Score', y='JobSatisfaction',
                color='Career_Cluster', color_discrete_map=CLUSTER_COLORS,
                hover_data=['JobRole', 'Department', 'YearsSinceLastPromotion'],
                title="Risk Score vs Job Satisfaction",
                size='MonthlyIncome', size_max=15,
                opacity=0.7
            )
            fig_scatter.update_layout(height=320, plot_bgcolor='white',
                                      paper_bgcolor='white')
            st.plotly_chart(fig_scatter, use_container_width=True)

    # Suggested actions table
    st.markdown('<div class="section-header">📋 Employees Needing Intervention + Recommended Actions</div>',
                unsafe_allow_html=True)

    def suggested_action(row):
        actions = []
        if row['YearsSinceLastPromotion'] >= 3:
            actions.append("🚀 Schedule Promotion Review")
        if row['TrainingTimesLastYear'] < 2:
            actions.append("📚 Enroll in Training Program")
        if row['YearsWithCurrManager'] > 5:
            actions.append("🔄 Consider Manager Rotation")
        if row['JobSatisfaction'] <= 2:
            actions.append("💬 1-on-1 Engagement Meeting")
        return " | ".join(actions) if actions else "✅ Monitor Quarterly"

    if len(ret_df) > 0:
        ret_display = ret_df[['Department', 'JobRole', 'Career_Cluster',
                               'YearsSinceLastPromotion', 'TrainingTimesLastYear',
                               'YearsWithCurrManager', 'JobSatisfaction',
                               'Promotion_Gap_Risk_Score']].copy()
        ret_display['Suggested Action'] = ret_df.apply(suggested_action, axis=1)
        ret_display = ret_display.sort_values('Promotion_Gap_Risk_Score',
                                              ascending=False).head(20).reset_index(drop=True)
        ret_display.index += 1
        st.dataframe(ret_display, use_container_width=True)
    else:
        st.info("No retention opportunities found with current filters.")


# ══════════════════════════════════════════════════════════════════════════════
# TAB 4 — MANAGERIAL INSIGHTS
# ══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-header">👔 Manager Tenure vs Career Growth</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Manager stability vs Promotion Gap
        mgr_bins = pd.cut(df['YearsWithCurrManager'],
                          bins=[0, 2, 5, 10, 100],
                          labels=['0-2y', '2-5y', '5-10y', '10y+'])
        mgr_analysis = df.groupby(mgr_bins, observed=True)['YearsSinceLastPromotion'].mean().reset_index()
        mgr_analysis.columns = ['Manager Tenure', 'Avg Promotion Gap']

        fig_mgr = px.bar(
            mgr_analysis, x='Manager Tenure', y='Avg Promotion Gap',
            color='Avg Promotion Gap',
            color_continuous_scale=['#00A86B', '#FFEB3B', '#FA4616'],
            text=mgr_analysis['Avg Promotion Gap'].round(1),
            title="Manager Tenure vs Avg Promotion Gap"
        )
        fig_mgr.update_layout(height=320, plot_bgcolor='white',
                              paper_bgcolor='white', showlegend=False)
        fig_mgr.update_traces(textposition='outside')
        st.plotly_chart(fig_mgr, use_container_width=True)

    with col2:
        # Manager stability vs Attrition
        mgr_attr = df.groupby(mgr_bins, observed=True)['Attrition'].mean().reset_index()
        mgr_attr.columns = ['Manager Tenure', 'Attrition Rate']
        mgr_attr['Attrition Rate'] = (mgr_attr['Attrition Rate'] * 100).round(1)

        fig_mgr_attr = px.line(
            mgr_attr, x='Manager Tenure', y='Attrition Rate',
            markers=True,
            title="Manager Tenure vs Attrition Rate (%)",
            line_shape='spline'
        )
        fig_mgr_attr.update_traces(line_color=DARK_BLUE, line_width=3,
                                   marker_size=10, marker_color=ORANGE)
        fig_mgr_attr.update_layout(height=320, plot_bgcolor='white',
                                   paper_bgcolor='white')
        st.plotly_chart(fig_mgr_attr, use_container_width=True)

    # Team stagnation patterns
    st.markdown('<div class="section-header">🏢 Department Stagnation Patterns</div>',
                unsafe_allow_html=True)

    stagnation_metrics = df.groupby('Department').agg(
        Avg_Promo_Gap=('YearsSinceLastPromotion', 'mean'),
        Avg_Role_Years=('YearsInCurrentRole', 'mean'),
        Avg_Mgr_Stability=('YearsWithCurrManager', 'mean'),
        Avg_Training=('TrainingTimesLastYear', 'mean'),
        Attrition_Rate=('Attrition', 'mean'),
        High_Risk_Count=('Risk_Category', lambda x: (x == 'High Risk').sum())
    ).round(2).reset_index()

    fig_multi = make_subplots(
        rows=1, cols=3,
        subplot_titles=['Avg Promotion Gap', 'Avg Role Stagnation',
                        'High Risk Count'],
    )

    colors_dept = [DARK_BLUE, ACCENT_GREEN, ORANGE]

    for i, (col, title) in enumerate(zip(
            ['Avg_Promo_Gap', 'Avg_Role_Years', 'High_Risk_Count'],
            ['Avg Promo Gap', 'Avg Role Years', 'High Risk Count'])):
        fig_multi.add_trace(
            go.Bar(x=stagnation_metrics['Department'],
                   y=stagnation_metrics[col],
                   marker_color=colors_dept,
                   name=title, showlegend=False,
                   text=stagnation_metrics[col].round(1),
                   textposition='outside'),
            row=1, col=i+1
        )

    fig_multi.update_layout(height=320, plot_bgcolor='white',
                            paper_bgcolor='white',
                            margin=dict(t=60, b=20))
    st.plotly_chart(fig_multi, use_container_width=True)

    st.dataframe(stagnation_metrics, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 5 — EMPLOYEE EXPLORER
# ══════════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown('<div class="section-header">🔍 Employee Data Explorer</div>',
                unsafe_allow_html=True)

    display_cols = ['Department', 'JobRole', 'Age', 'MonthlyIncome',
                    'YearsAtCompany', 'YearsSinceLastPromotion',
                    'YearsInCurrentRole', 'TrainingTimesLastYear',
                    'Career_Cluster', 'Risk_Category',
                    'Promotion_Gap_Risk_Score', 'Retention_Opportunity']

    explorer_df = df[display_cols].copy().reset_index(drop=True)
    explorer_df.index += 1

    st.markdown(f"Showing **{len(explorer_df):,} employees** matching your filters.")
    st.dataframe(explorer_df, use_container_width=True, height=400)

    # Download button
    csv_data = explorer_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Filtered Data as CSV",
        data=csv_data,
        file_name="career_progression_filtered.csv",
        mime="text/csv",
    )

    # Risk distribution for filtered set
    st.markdown('<div class="section-header">📊 Risk Score Distribution (Filtered)</div>',
                unsafe_allow_html=True)
    fig_hist = px.histogram(
        df, x='Promotion_Gap_Risk_Score', nbins=30,
        color='Risk_Category', color_discrete_map=RISK_COLORS,
        marginal='box',
        title="Promotion Gap Risk Score Distribution"
    )
    fig_hist.update_layout(height=350, plot_bgcolor='white', paper_bgcolor='white')
    st.plotly_chart(fig_hist, use_container_width=True)


# ─── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    🚀 Developed by 
  <a href="https://www.linkedin.com/in/sagar-sonali" target="_blank"
  style="color:#6F4E37;font-weight:600;text-decoration:none;">
  Sonali Sagar
  </a>
</div>
""", unsafe_allow_html=True)