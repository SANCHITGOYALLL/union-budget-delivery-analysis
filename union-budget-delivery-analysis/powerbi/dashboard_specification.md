# Power BI Dashboard Specification & Implementation Guide

**Project Title**: Union Budget Delivery — 20-Year Analysis (FY 2005-06 to FY 2024-25)  
**Target File**: `powerbi/Union_Budget_Delivery.pbix`  
**Fiscal Calendar Standard**: April 1 to March 31  

---

## 🎨 Executive Design System

- **Color Palette**:
  - **Primary Corporate Navy**: `#1B365D` (Headers, Primary Cards)
  - **Accent Slate Blue**: `#2C3E50` (Chart Lines, Secondary Cards)
  - **Delivery High Teal**: `#008080` (Delivery Ratio ≥ 95%)
  - **Delivery Moderate Amber**: `#F39C12` (Delivery Ratio 88% - 94.9%)
  - **Delivery Low Crimson**: `#C0392B` (Delivery Ratio < 88%)
  - **Capital Expenditure Purple**: `#6C5CE7`
  - **Revenue Expenditure Soft Slate**: `#7F8C8D`
- **Typography**: Segoe UI / Segoe UI Semibold
- **Canvas Size**: 16:9 Widescreen (1920 x 1080 px)

---

## 📊 Page-by-Page Visual Architecture

### PAGE 1 — Executive Overview
**Header Title**: `Union Budget Delivery — 20-Year Overview`  
**Subtitle**: `Macro Analysis of Government Allocation vs Actual Expenditure (FY 2005-06 to FY 2024-25)`

#### 1. Top KPI Summary Strip (5 Cards)
- **Card 1**: `Total Budget Allocated` (`[Total Budget]` in ₹ Cr)
- **Card 2**: `Total Actual Spent` (`[Total Actual Expenditure]` in ₹ Cr)
- **Card 3**: `Overall Delivery Ratio` (`[Delivery Ratio %]` formatted as 94.15%)
- **Card 4**: `Total Delivery Gap` (`[Delivery Gap]` in ₹ Cr)
- **Card 5**: `Capital Intensity %` (`[Capital Expenditure Share]` formatted as 16.4%)

#### 2. Main Visual Canvas
- **Visual 1 (Top Left - Combo Chart)**: `Budget Estimate vs Actual Expenditure Trend Over 20 Years`
  - X-Axis: `Dim_Date[Financial_Year]`
  - Y-Axis (Bar): `[Total Budget]` vs `[Total Actual Expenditure]`
  - Line Y-Axis: `[Delivery Ratio]`
- **Visual 2 (Top Right - Donut Chart)**: `20-Year Expenditure Share by Sector`
  - Category: `Dim_Ministry[Sector]`
  - Values: `[Total Actual Expenditure]`
- **Visual 3 (Bottom Left - Horizontal Bar Chart)**: `Top 10 Ministries by 20-Year Expenditure`
  - Y-Axis: `Dim_Ministry[Ministry]`
  - X-Axis: `[Total Actual Expenditure]`
- **Visual 4 (Bottom Right - Stacked Area Chart)**: `Capital vs Revenue Expenditure Evolution`
  - X-Axis: `Dim_Date[Financial_Year]`
  - Values: `[Total Capital Expenditure]` & `[Total Revenue Expenditure]`

#### 3. Global Interactive Slicers (Top Right Header Panel)
- `Financial Year` (Multi-select dropdown)
- `Sector` (Dropdown)
- `Ministry` (Searchable Dropdown)

---

### PAGE 2 — Budget Delivery Analysis
**Header Title**: `Where Does Budget Allocation Translate Into Actual Spending?`  
**Subtitle**: `Evaluating Delivery Ratios, Fiscal Gaps, and Underspending Patterns Across Ministries`

#### 1. KPI Cards & Performance Summary
- **KPI 1**: `Avg Annual Delivery Gap` (`[Delivery Gap] / 20` in ₹ Cr)
- **KPI 2**: `Highest Underspending Ministry` (`Jal Shakti / Water Resources`)
- **KPI 3**: `Highest Delivery Ratio Ministry` (`Ministry of Road Transport and Highways`)

#### 2. Main Visual Canvas
- **Visual 1 (Full Width Top - Clustered Column Chart)**: `Annual Delivery Gap & Budget Variance (FY 2005-06 to FY 2024-25)`
  - X-Axis: `Dim_Date[Financial_Year]`
  - Y-Axis: `[Delivery Gap]` (Bar)
  - Color Conditional Formatting: Red fill for positive Delivery Gap (underspending); Green for over-spending.
- **Visual 2 (Middle Left - Matrix Table)**: `Ministry Delivery Performance & Underspending Scorecard`
  - Rows: `Dim_Ministry[Ministry]`, `Dim_Ministry[Sector]`
  - Values: `[Total Budget]`, `[Total Actual Expenditure]`, `[Total Delivery Gap]`, `[Delivery Ratio %]`
  - Conditional Formatting: Background color rules applied to `[Delivery Ratio %]` (Green ≥95%, Amber 88-94.9%, Red <88%).
- **Visual 3 (Middle Right - Scatter Plot)**: `Budget Allocation Size vs Delivery Efficiency`
  - X-Axis: `[Total Budget]`
  - Y-Axis: `[Delivery Ratio]`
  - Legend: `Dim_Ministry[Sector]`
  - Tooltip: Ministry details and delivery gap.

---

### PAGE 3 — Sectoral Reprioritisation
**Header Title**: `How Government Spending Priorities Changed Over 20 Years`  
**Subtitle**: `Analyzing 20-Year Sector Share Shifts, Growth CAGRs, and Priority Re-allocations`

#### 1. Visual Architecture
- **Visual 1 (Top Left - Slope / Ribbon Chart)**: `Beginning vs Ending Period Sector Share Shift (FY06 vs FY25)`
  - Dimensions: `Dim_Ministry[Sector]`
  - Values: `[Beginning Period Sector Share]` vs `[Ending Period Sector Share]`
  - Highlights: Infrastructure (+8.5% share gain) vs Defence (-3.2% share shift).
- **Visual 2 (Top Right - Clustered Bar Chart)**: `20-Year Sector Compound Annual Growth Rate (CAGR %)`
  - Y-Axis: `Dim_Ministry[Sector]`
  - X-Axis: `[20-Year CAGR]`
- **Visual 3 (Bottom Canvas - 100% Stacked Area Chart)**: `Annual Sector Expenditure Share Trend (FY 2005-06 to FY 2024-25)`
  - X-Axis: `Dim_Date[Financial_Year]`
  - Y-Axis: `[Total Actual Expenditure]` (Normalized to 100%)
  - Legend: `Dim_Ministry[Sector]`

---

### PAGE 4 — Ministry Deep Dive
**Header Title**: `Ministry Financial Deep Dive: Dynamic Analytical Portal`  
**Subtitle**: `[Selected Ministry Subtitle]` *(Uses Dynamic DAX Title Measure)*

#### 1. Ministry Selector & Single-Entity Drilldown
- Single-select Slicer for `Dim_Ministry[Ministry]`

#### 2. Visual Layout
- **KPI Row**: `Selected Ministry 20-Year Budget`, `Actual Expenditure`, `Delivery Ratio %`, `Total Delivery Gap`, `Ministry National Expenditure Rank`.
- **Visual 1 (Left - Line Chart)**: `Historical Budget vs Actual Expenditure (FY 2005-06 to FY 2024-25)`
  - X-Axis: `Dim_Date[Financial_Year]`
  - Lines: `[Total Budget]`, `[Total Actual Expenditure]`, `[Total Revised Estimate]`
- **Visual 2 (Right Top - Combo Chart)**: `Actual YoY Growth % vs Delivery Ratio %`
  - X-Axis: `Dim_Date[Financial_Year]`
  - Bars: `[Actual YoY Growth]`
  - Line: `[Delivery Ratio %]`
- **Visual 3 (Right Bottom - Donut Chart)**: `Capital vs Revenue Expenditure Split`
  - Values: `[Total Capital Expenditure]` vs `[Total Revenue Expenditure]`

---

## 🛠️ Step-by-Step Power BI Desktop PBIX Building Guide

1. **Open Power BI Desktop**: Click `Get Data` -> `Text/CSV`.
2. **Import Processed Files**:
   - `data/processed/fact_budget.csv`
   - `data/processed/dim_date.csv`
   - `data/processed/dim_ministry.csv`
3. **Establish Model Relationships**:
   - `Fact_Budget[Financial_Year_Key]` -> `Dim_Date[Date_Key]` (1-to-Many, Single direction)
   - `Fact_Budget[Ministry_Key]` -> `Dim_Ministry[Ministry_Key]` (1-to-Many, Single direction)
4. **Mark Date Table**:
   - Right-click `Dim_Date` -> `Mark as Date Table` -> Select `Date_Key` or `Financial_Year`.
5. **Create DAX Measure Tables**:
   - Click `New Table` -> Name it `_Measures`.
   - Copy DAX formulas from `powerbi/dax_measures.dax` and build all measures.
6. **Create Canvas Layouts**:
   - Build Page 1, Page 2, Page 3, Page 4 following the exact visual layout specifications above.
7. **Save PBIX**: Save as `powerbi/Union_Budget_Delivery.pbix`.
