# Data Dictionary & Schema Specification

**Project**: Union Budget Delivery — 20-Year Analysis (FY 2005-06 to FY 2024-25)  

---

## 1. Fact Table: `Fact_Budget`

Primary storage table containing financial allocations, revised estimates, and actual delivery metrics.

| Column Name | SQL Data Type | Power BI Type | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `Budget_ID` | `INT PRIMARY KEY` | `Int64` | Unique surrogate key for budget line item | `1001` |
| `Financial_Year_Key` | `INT (FK)` | `Int64` | Foreign key linking to `Dim_Date[Date_Key]` | `200504` |
| `Ministry_Key` | `INT (FK)` | `Int64` | Foreign key linking to `Dim_Ministry[Ministry_Key]` | `101` |
| `Budget_Estimate` | `DECIMAL(15,4)` | `Decimal` | Initial budget allocation approved in parliament (₹ Cr) | `89000.0000` |
| `Revised_Estimate` | `DECIMAL(15,4)` | `Decimal` | Mid-year revised allocation target (₹ Cr) | `87500.0000` |
| `Actual_Expenditure` | `DECIMAL(15,4)` | `Decimal` | Final audited actual expenditure incurred (₹ Cr) | `86330.0000` |
| `Revenue_Expenditure` | `DECIMAL(15,4)` | `Decimal` | Operational / recurring expenditure (salaries, subsidies, pensions) (₹ Cr) | `53524.6000` |
| `Capital_Expenditure` | `DECIMAL(15,4)` | `Decimal` | Asset creation expenditure (infrastructure, equipment, weapons) (₹ Cr) | `32805.4000` |
| `Allocation_Type` | `VARCHAR(100)` | `String` | Expenditure classification type | `Mandatory Capital` |

---

## 2. Dimension Table: `Dim_Date`

Fiscal calendar dimension table structured for Indian fiscal years (April to March).

| Column Name | SQL Data Type | Power BI Type | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `Date_Key` | `INT PRIMARY KEY` | `Int64` | Fiscal date surrogate key (YYYY04) | `200504` |
| `Financial_Year` | `VARCHAR(15)` | `String` | Full Financial Year string label | `FY 2005-06` |
| `FY_Start` | `INT` | `Int64` | Starting calendar year of fiscal year | `2005` |
| `FY_End` | `INT` | `Int64` | Ending calendar year of fiscal year | `2006` |
| `FY_Label` | `VARCHAR(10)` | `String` | Short FY label | `2005-06` |
| `Year_Number` | `INT` | `Int64` | Integer index for year ordering | `2005` |

---

## 3. Dimension Table: `Dim_Ministry`

Ministry and departmental dimension hierarchy.

| Column Name | SQL Data Type | Power BI Type | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `Ministry_Key` | `INT PRIMARY KEY` | `Int64` | Ministry surrogate key | `101` |
| `Ministry` | `VARCHAR(150)` | `String` | Standardized Union Ministry Name | `Ministry of Defence` |
| `Department` | `VARCHAR(150)` | `String` | Standardized Department Name | `Department of Defence` |
| `Sector` | `VARCHAR(100)` | `String` | Macro Functional Sector | `Defence` |

---

## 4. Master Processed File: `master_budget_delivery_processed.csv`

Flattened analytical dataset containing all facts, dimensions, and derived metrics.

| Field Name | Type | Description |
| :--- | :--- | :--- |
| `Budget_ID` | `Integer` | Surrogate ID |
| `Financial_Year` | `String` | Financial Year string |
| `Ministry` | `String` | Standardized Ministry Name |
| `Department` | `String` | Department Name |
| `Sector` | `String` | Sector Category |
| `Budget_Estimate` | `Float` | Initial budget allocation (₹ Cr) |
| `Revised_Estimate` | `Float` | Revised budget allocation (₹ Cr) |
| `Actual_Expenditure` | `Float` | Final audited actual spending (₹ Cr) |
| `Revenue_Expenditure` | `Float` | Revenue component (₹ Cr) |
| `Capital_Expenditure` | `Float` | Capital component (₹ Cr) |
| `Previous_Year_Budget` | `Float` | Previous year BE (₹ Cr) |
| `Previous_Year_Actual` | `Float` | Previous year Actual (₹ Cr) |
| `Budget_Growth` | `Float` | Budget YoY Growth Rate |
| `Actual_Growth` | `Float` | Actual Spending YoY Growth Rate |
| `Delivery_Gap` | `Float` | `Budget_Estimate - Actual_Expenditure` (₹ Cr) |
| `Delivery_Gap_Pct` | `Float` | `Delivery_Gap / Budget_Estimate` |
| `Delivery_Ratio` | `Float` | `Actual_Expenditure / Budget_Estimate` |
| `Capital_Share` | `Float` | `Capital_Expenditure / Actual_Expenditure` |
| `Revenue_Share` | `Float` | `Revenue_Expenditure / Actual_Expenditure` |
