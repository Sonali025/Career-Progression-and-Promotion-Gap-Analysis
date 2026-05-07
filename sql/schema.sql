-- =============================================================================
-- MySQL Schema — Career Progression & Promotion Gap Analysis
-- Database: hr_analytics_db
-- Palo Alto Networks HR Analytics Project
-- =============================================================================

CREATE DATABASE IF NOT EXISTS hr_analytics_db;
USE hr_analytics_db;

-- ─── MAIN EMPLOYEE CAREER TABLE ──────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS employee_career_data (
    employee_id            INT AUTO_INCREMENT PRIMARY KEY,

    -- Demographics
    age                    INT,
    gender                 VARCHAR(10),
    marital_status         VARCHAR(20),
    education              INT COMMENT '1=Below College, 2=College, 3=Bachelor, 4=Master, 5=Doctor',
    education_field        VARCHAR(50),

    -- Job Info
    department             VARCHAR(50),
    job_role               VARCHAR(60),
    job_level              INT,
    job_satisfaction       INT COMMENT '1=Low, 2=Medium, 3=High, 4=Very High',
    job_involvement        INT,
    over_time              VARCHAR(5),
    business_travel        VARCHAR(30),

    -- Compensation
    monthly_income         DECIMAL(10,2),
    monthly_rate           DECIMAL(10,2),
    daily_rate             DECIMAL(10,2),
    hourly_rate            DECIMAL(10,2),
    percent_salary_hike    INT,
    stock_option_level     INT,

    -- Career Progression
    years_at_company            INT,
    years_in_current_role       INT,
    years_since_last_promotion  INT,
    years_with_curr_manager     INT,
    total_working_years         INT,
    num_companies_worked        INT,

    -- Performance & Wellbeing
    performance_rating          INT COMMENT '1=Low, 2=Good, 3=Excellent, 4=Outstanding',
    environment_satisfaction    INT,
    relationship_satisfaction   INT,
    work_life_balance           INT,
    training_times_last_year    INT,
    distance_from_home          INT,

    -- Outcome
    attrition                   TINYINT(1) COMMENT '0=Stayed, 1=Left',

    -- Engineered Features
    promotion_gap_ratio          DECIMAL(5,4),
    role_stagnation_index        DECIMAL(5,4),
    training_intensity_score     DECIMAL(5,4),
    manager_stability_indicator  DECIMAL(5,4),

    -- ML Outputs
    career_cluster               VARCHAR(40),
    promotion_gap_risk_score     DECIMAL(6,2),
    risk_category                VARCHAR(20),
    retention_opportunity        TINYINT(1),
    training_need_indicator      TINYINT(1),
    manager_stability_impact     VARCHAR(10),

    -- Metadata
    created_at                   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at                   TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,

    -- Indexes for common query patterns
    INDEX idx_department        (department),
    INDEX idx_job_role          (job_role),
    INDEX idx_attrition         (attrition),
    INDEX idx_risk_category     (risk_category),
    INDEX idx_career_cluster    (career_cluster),
    INDEX idx_retention         (retention_opportunity)
);

-- =============================================================================
-- ANALYTICAL VIEWS
-- =============================================================================

-- View 1: Department-Level Summary
CREATE OR REPLACE VIEW vw_department_summary AS
SELECT
    department,
    COUNT(*)                                AS total_employees,
    ROUND(AVG(years_since_last_promotion),2) AS avg_promotion_gap,
    ROUND(AVG(years_in_current_role),2)     AS avg_role_years,
    ROUND(AVG(monthly_income),2)            AS avg_monthly_income,
    ROUND(AVG(training_times_last_year),2)  AS avg_training_times,
    SUM(attrition)                          AS total_attrition,
    ROUND(AVG(attrition)*100,1)             AS attrition_rate_pct,
    SUM(retention_opportunity)              AS retention_opportunities,
    SUM(CASE WHEN risk_category='High Risk' THEN 1 ELSE 0 END) AS high_risk_count
FROM employee_career_data
GROUP BY department;

-- View 2: Job Role Promotion Analysis
CREATE OR REPLACE VIEW vw_role_promotion_analysis AS
SELECT
    job_role,
    department,
    COUNT(*)                                AS employee_count,
    ROUND(AVG(years_since_last_promotion),2) AS avg_promotion_gap,
    ROUND(AVG(years_in_current_role),2)     AS avg_role_stagnation,
    ROUND(AVG(promotion_gap_risk_score),2)  AS avg_risk_score,
    ROUND(AVG(attrition)*100,1)             AS attrition_rate_pct
FROM employee_career_data
GROUP BY job_role, department
ORDER BY avg_promotion_gap DESC;

-- View 3: Career Cluster Profiles
CREATE OR REPLACE VIEW vw_cluster_profiles AS
SELECT
    career_cluster,
    COUNT(*)                                AS cluster_size,
    ROUND(AVG(promotion_gap_ratio),3)       AS avg_promotion_gap_ratio,
    ROUND(AVG(role_stagnation_index),3)     AS avg_role_stagnation,
    ROUND(AVG(training_intensity_score),3)  AS avg_training_intensity,
    ROUND(AVG(manager_stability_indicator),3) AS avg_mgr_stability,
    ROUND(AVG(monthly_income),2)            AS avg_monthly_income,
    ROUND(AVG(attrition)*100,1)             AS attrition_rate_pct,
    SUM(retention_opportunity)              AS retention_opportunities
FROM employee_career_data
GROUP BY career_cluster;

-- View 4: High-Risk Employees
CREATE OR REPLACE VIEW vw_high_risk_employees AS
SELECT
    employee_id,
    department,
    job_role,
    age,
    career_cluster,
    years_since_last_promotion,
    years_in_current_role,
    monthly_income,
    promotion_gap_risk_score,
    training_need_indicator
FROM employee_career_data
WHERE risk_category = 'High Risk'
  AND attrition = 0
ORDER BY promotion_gap_risk_score DESC;

-- =============================================================================
-- SAMPLE ANALYTICAL QUERIES
-- =============================================================================

-- Query 1: Average promotion gap and role stagnation by department
SELECT
    department,
    AVG(years_since_last_promotion) AS avg_promo_gap,
    AVG(years_in_current_role)      AS avg_role_years
FROM employee_career_data
GROUP BY department;

-- Query 2: Risk distribution by department
SELECT
    department,
    risk_category,
    COUNT(*) AS employee_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY department), 1) AS pct
FROM employee_career_data
GROUP BY department, risk_category;

-- Query 3: Cluster attrition comparison
SELECT
    career_cluster,
    COUNT(*) AS total,
    SUM(attrition) AS attrition_count,
    ROUND(AVG(attrition)*100,1) AS attrition_rate
FROM employee_career_data
GROUP BY career_cluster
ORDER BY attrition_rate DESC;

-- Query 4: Manager stability impact on promotion gap
SELECT
    manager_stability_impact,
    ROUND(AVG(years_since_last_promotion),2) AS avg_promotion_gap,
    ROUND(AVG(attrition)*100,1) AS attrition_rate
FROM employee_career_data
GROUP BY manager_stability_impact;

-- Query 5: Employees needing training intervention
SELECT
    department,
    job_role,
    COUNT(*) AS needs_training
FROM employee_career_data
WHERE training_need_indicator = 1
  AND attrition = 0
GROUP BY department, job_role
ORDER BY needs_training DESC;

-- Query 6: Top 10 job roles with highest promotion stagnation
SELECT
    job_role,
    ROUND(AVG(years_since_last_promotion),1) AS avg_gap,
    COUNT(*) AS employees
FROM employee_career_data
GROUP BY job_role
ORDER BY avg_gap DESC
LIMIT 10;