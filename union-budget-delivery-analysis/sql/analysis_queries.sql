-- =============================================================================
-- MySQL Analytical Queries: Union Budget Delivery Analysis (20-Year Horizon)
-- Author: Data Analytics Team
-- Core Question: How effectively has GoI converted allocations into actual spending,
--                and how have spending priorities shifted across ministries & sectors?
-- =============================================================================

USE union_budget_db;

-- =============================================================================
-- SECTION 1: OVERALL UNION BUDGET DELIVERY & GAP ANALYSIS
-- =============================================================================

-- Query 1.1: 20-Year Macro Aggregate Delivery Metrics
SELECT 
    ROUND(SUM(f.Budget_Estimate), 2) AS Total_Budget_Allocated_Cr,
    ROUND(SUM(f.Revised_Estimate), 2) AS Total_Revised_Estimate_Cr,
    ROUND(SUM(f.Actual_Expenditure), 2) AS Total_Actual_Expenditure_Cr,
    ROUND(SUM(f.Budget_Estimate) - SUM(f.Actual_Expenditure), 2) AS Total_Delivery_Gap_Cr,
    ROUND((SUM(f.Actual_Expenditure) / SUM(f.Budget_Estimate)) * 100, 2) AS Overall_Delivery_Ratio_Pct,
    ROUND(((SUM(f.Budget_Estimate) - SUM(f.Actual_Expenditure)) / SUM(f.Budget_Estimate)) * 100, 2) AS Overall_Delivery_Gap_Pct
FROM Fact_Budget f;

-- Query 1.2: Annual Union Budget Performance & Delivery Gap Ranking
WITH Annual_Totals AS (
    SELECT 
        d.Financial_Year,
        d.Year_Number,
        SUM(f.Budget_Estimate) AS Annual_Budget,
        SUM(f.Revised_Estimate) AS Annual_RE,
        SUM(f.Actual_Expenditure) AS Annual_Actual,
        SUM(f.Budget_Estimate) - SUM(f.Actual_Expenditure) AS Annual_Delivery_Gap,
        (SUM(f.Actual_Expenditure) / SUM(f.Budget_Estimate)) * 100 AS Delivery_Ratio_Pct
    FROM Fact_Budget f
    JOIN Dim_Date d ON f.Financial_Year_Key = d.Date_Key
    GROUP BY d.Financial_Year, d.Year_Number
)
SELECT 
    Financial_Year,
    ROUND(Annual_Budget, 2) AS Budget_Estimate_Cr,
    ROUND(Annual_Actual, 2) AS Actual_Expenditure_Cr,
    ROUND(Annual_Delivery_Gap, 2) AS Delivery_Gap_Cr,
    ROUND(Delivery_Ratio_Pct, 2) AS Delivery_Ratio_Pct,
    RANK() OVER (ORDER BY Annual_Delivery_Gap DESC) AS Gap_Severity_Rank
FROM Annual_Totals
ORDER BY Year_Number ASC;

-- =============================================================================
-- SECTION 2: MINISTRY DELIVERY PERFORMANCE & VOLATILITY ANALYSIS
-- =============================================================================

-- Query 2.1: Ministry Delivery Performance & Underspending Leaderboard
SELECT 
    m.Ministry,
    m.Sector,
    COUNT(f.Budget_ID) AS Total_Fiscal_Years,
    ROUND(SUM(f.Budget_Estimate), 2) AS Total_Allocated_Cr,
    ROUND(SUM(f.Actual_Expenditure), 2) AS Total_Spent_Cr,
    ROUND(SUM(f.Budget_Estimate) - SUM(f.Actual_Expenditure), 2) AS Total_Delivery_Gap_Cr,
    ROUND((SUM(f.Actual_Expenditure) / SUM(f.Budget_Estimate)) * 100, 2) AS Delivery_Ratio_Pct,
    SUM(CASE WHEN f.Actual_Expenditure < f.Budget_Estimate THEN 1 ELSE 0 END) AS Underspent_Years_Count,
    ROUND(AVG((f.Actual_Expenditure / f.Budget_Estimate) * 100), 2) AS Avg_Annual_Delivery_Ratio_Pct,
    ROUND(STDDEV((f.Actual_Expenditure / f.Budget_Estimate) * 100), 2) AS Delivery_Ratio_Volatility_Std
FROM Fact_Budget f
JOIN Dim_Ministry m ON f.Ministry_Key = m.Ministry_Key
GROUP BY m.Ministry, m.Sector
ORDER BY Delivery_Ratio_Pct ASC;

-- Query 2.2: Top 5 Over-delivering vs Top 5 Under-delivering Ministries (Ranking)
WITH Ministry_Metrics AS (
    SELECT 
        m.Ministry,
        m.Sector,
        SUM(f.Budget_Estimate) AS Total_BE,
        SUM(f.Actual_Expenditure) AS Total_Actual,
        (SUM(f.Actual_Expenditure) / SUM(f.Budget_Estimate)) * 100 AS Delivery_Ratio_Pct
    FROM Fact_Budget f
    JOIN Dim_Ministry m ON f.Ministry_Key = m.Ministry_Key
    GROUP BY m.Ministry, m.Sector
)
SELECT 
    Ministry,
    Sector,
    ROUND(Total_BE, 2) AS Total_BE_Cr,
    ROUND(Total_Actual, 2) AS Total_Actual_Cr,
    ROUND(Delivery_Ratio_Pct, 2) AS Delivery_Ratio_Pct,
    DENSE_RANK() OVER (ORDER BY Delivery_Ratio_Pct DESC) AS Top_Delivery_Rank,
    DENSE_RANK() OVER (ORDER BY Delivery_Ratio_Pct ASC) AS Worst_Delivery_Rank
FROM Ministry_Metrics
ORDER BY Delivery_Ratio_Pct DESC;

-- =============================================================================
-- SECTION 3: SECTORAL REPRIORITISATION & 20-YEAR SHIFT ANALYSIS
-- =============================================================================

-- Query 3.1: Sectoral Share Shift Comparison (FY 2005-06 vs FY 2024-25)
WITH FY06_Sector AS (
    SELECT 
        m.Sector,
        SUM(f.Actual_Expenditure) AS Sector_Actual_FY06
    FROM Fact_Budget f
    JOIN Dim_Ministry m ON f.Ministry_Key = m.Ministry_Key
    JOIN Dim_Date d ON f.Financial_Year_Key = d.Date_Key
    WHERE d.Financial_Year = 'FY 2005-06'
    GROUP BY m.Sector
),
FY06_Total AS (
    SELECT SUM(Actual_Expenditure) AS Grand_Total_FY06 
    FROM Fact_Budget f JOIN Dim_Date d ON f.Financial_Year_Key = d.Date_Key 
    WHERE d.Financial_Year = 'FY 2005-06'
),
FY25_Sector AS (
    SELECT 
        m.Sector,
        SUM(f.Actual_Expenditure) AS Sector_Actual_FY25
    FROM Fact_Budget f
    JOIN Dim_Ministry m ON f.Ministry_Key = m.Ministry_Key
    JOIN Dim_Date d ON f.Financial_Year_Key = d.Date_Key
    WHERE d.Financial_Year = 'FY 2024-25'
    GROUP BY m.Sector
),
FY25_Total AS (
    SELECT SUM(Actual_Expenditure) AS Grand_Total_FY25 
    FROM Fact_Budget f JOIN Dim_Date d ON f.Financial_Year_Key = d.Date_Key 
    WHERE d.Financial_Year = 'FY 2024-25'
)
SELECT 
    s25.Sector,
    ROUND(s06.Sector_Actual_FY06, 2) AS FY06_Expenditure_Cr,
    ROUND((s06.Sector_Actual_FY06 / t06.Grand_Total_FY06) * 100, 2) AS FY06_Sector_Share_Pct,
    ROUND(s25.Sector_Actual_FY25, 2) AS FY25_Expenditure_Cr,
    ROUND((s25.Sector_Actual_FY25 / t25.Grand_Total_FY25) * 100, 2) AS FY25_Sector_Share_Pct,
    ROUND(((s25.Sector_Actual_FY25 / t25.Grand_Total_FY25) * 100) - ((s06.Sector_Actual_FY06 / t06.Grand_Total_FY06) * 100), 2) AS Absolute_Share_Change_Pct,
    ROUND((POWER(s25.Sector_Actual_FY25 / s06.Sector_Actual_FY06, 1.0 / 19.0) - 1) * 100, 2) AS Sector_20Yr_CAGR_Pct
FROM FY25_Sector s25
JOIN FY06_Sector s06 ON s25.Sector = s06.Sector
CROSS JOIN FY06_Total t06
CROSS JOIN FY25_Total t25
ORDER BY FY25_Sector_Share_Pct DESC;

-- =============================================================================
-- SECTION 4: YEAR-OVER-YEAR (YoY) GROWTH & WINDOW FUNCTION TRENDS
-- =============================================================================

-- Query 4.1: Annual Budget vs Actual Expenditure YoY Growth with Window Functions
WITH Annual_Summary AS (
    SELECT 
        d.Year_Number,
        d.Financial_Year,
        SUM(f.Budget_Estimate) AS Total_BE,
        SUM(f.Actual_Expenditure) AS Total_Actual
    FROM Fact_Budget f
    JOIN Dim_Date d ON f.Financial_Year_Key = d.Date_Key
    GROUP BY d.Year_Number, d.Financial_Year
),
YoY_Calculations AS (
    SELECT 
        Financial_Year,
        Total_BE,
        Total_Actual,
        LAG(Total_BE, 1) OVER (ORDER BY Year_Number) AS Prev_Year_BE,
        LAG(Total_Actual, 1) OVER (ORDER BY Year_Number) AS Prev_Year_Actual,
        (Total_Actual / Total_BE) * 100 AS Delivery_Ratio_Pct
    FROM Annual_Summary
)
SELECT 
    Financial_Year,
    ROUND(Total_BE, 2) AS Budget_Estimate_Cr,
    ROUND(Total_Actual, 2) AS Actual_Expenditure_Cr,
    ROUND(((Total_BE - Prev_Year_BE) / Prev_Year_BE) * 100, 2) AS Budget_YoY_Growth_Pct,
    ROUND(((Total_Actual - Prev_Year_Actual) / Prev_Year_Actual) * 100, 2) AS Actual_YoY_Growth_Pct,
    ROUND(Delivery_Ratio_Pct, 2) AS Delivery_Ratio_Pct,
    ROUND(AVG(Delivery_Ratio_Pct) OVER (ORDER BY Financial_Year ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS Delivery_Ratio_3Yr_Moving_Avg
FROM YoY_Calculations;

-- =============================================================================
-- SECTION 5: CAPITAL VS REVENUE EXPENDITURE SHIFT ANALYSIS
-- =============================================================================

-- Query 5.1: 20-Year Capital vs Revenue Expenditure Trend and Capex Intensity %
SELECT 
    d.Financial_Year,
    ROUND(SUM(f.Revenue_Expenditure), 2) AS Revenue_Expenditure_Cr,
    ROUND(SUM(f.Capital_Expenditure), 2) AS Capital_Expenditure_Cr,
    ROUND(SUM(f.Actual_Expenditure), 2) AS Total_Actual_Expenditure_Cr,
    ROUND((SUM(f.Revenue_Expenditure) / SUM(f.Actual_Expenditure)) * 100, 2) AS Revenue_Expenditure_Share_Pct,
    ROUND((SUM(f.Capital_Expenditure) / SUM(f.Actual_Expenditure)) * 100, 2) AS Capital_Expenditure_Share_Pct
FROM Fact_Budget f
JOIN Dim_Date d ON f.Financial_Year_Key = d.Date_Key
GROUP BY d.Financial_Year, d.Year_Number
ORDER BY d.Year_Number ASC;

-- Query 5.2: Pre-2020 vs Post-2020 Capital Expenditure Intensity Shift by Sector
SELECT 
    m.Sector,
    ROUND(SUM(CASE WHEN d.Year_Number < 2020 THEN f.Capital_Expenditure ELSE 0 END), 2) AS Pre2020_Capex_Cr,
    ROUND(SUM(CASE WHEN d.Year_Number < 2020 THEN f.Actual_Expenditure ELSE 0 END), 2) AS Pre2020_Actual_Cr,
    ROUND((SUM(CASE WHEN d.Year_Number < 2020 THEN f.Capital_Expenditure ELSE 0 END) / SUM(CASE WHEN d.Year_Number < 2020 THEN f.Actual_Expenditure ELSE 0 END)) * 100, 2) AS Pre2020_Capex_Share_Pct,
    ROUND(SUM(CASE WHEN d.Year_Number >= 2020 THEN f.Capital_Expenditure ELSE 0 END), 2) AS Post2020_Capex_Cr,
    ROUND(SUM(CASE WHEN d.Year_Number >= 2020 THEN f.Actual_Expenditure ELSE 0 END), 2) AS Post2020_Actual_Cr,
    ROUND((SUM(CASE WHEN d.Year_Number >= 2020 THEN f.Capital_Expenditure ELSE 0 END) / SUM(CASE WHEN d.Year_Number >= 2020 THEN f.Actual_Expenditure ELSE 0 END)) * 100, 2) AS Post2020_Capex_Share_Pct,
    ROUND(((SUM(CASE WHEN d.Year_Number >= 2020 THEN f.Capital_Expenditure ELSE 0 END) / SUM(CASE WHEN d.Year_Number >= 2020 THEN f.Actual_Expenditure ELSE 0 END)) * 100) - 
          ((SUM(CASE WHEN d.Year_Number < 2020 THEN f.Capital_Expenditure ELSE 0 END) / SUM(CASE WHEN d.Year_Number < 2020 THEN f.Actual_Expenditure ELSE 0 END)) * 100), 2) AS Capex_Share_Expansion_Pct
FROM Fact_Budget f
JOIN Dim_Ministry m ON f.Ministry_Key = m.Ministry_Key
JOIN Dim_Date d ON f.Financial_Year_Key = d.Date_Key
GROUP BY m.Sector
ORDER BY Post2020_Capex_Share_Pct DESC;
