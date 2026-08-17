# Allocated vs Spent: 20-Year Analysis of Union Budget Delivery (FY 2005-06 to FY 2024-25)

[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](python/)
[![MySQL Star Schema](https://img.shields.io/badge/MySQL-8.0+-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](sql/)
[![Excel Dynamic Formulas](https://img.shields.io/badge/Excel-Advanced-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)](excel/)
[![Power BI & DAX](https://img.shields.io/badge/Power_BI-DAX_Engine-F2C811?style=for-the-badge&logo=power-bi&logoColor=black)](powerbi/)
[![Data Audit](https://img.shields.io/badge/Data_Reconciliation-Passed-008080?style=for-the-badge)](docs/data_reconciliation_report.md)

---

## 📌 Project Overview & Core Business Problem

The Government of India allocates trillions of rupees annually through the Union Budget across key ministries and sectors. However, budget allocations (**Budget Estimates / BE**) often diverge from actual final spending (**Actual Expenditure**) due to execution bottlenecks, administrative delays, mid-year reallocations, or macroeconomic shocks.

This end-to-end data analytics project analyzes **20 financial years of official Union Budget expenditure data (FY 2005-06 to FY 2024-25)** to answer one central question:

> **“How effectively has the Government of India converted budget allocations into actual expenditure, and how have spending priorities changed across ministries and sectors over time?”**

---

## 🏗️ End-to-End Data Pipeline Architecture

```text
               +------------------------------------+
               |   Government of India Public Data  |
               |  (Union Budget Expenditure Profile |
               |     & RBI Public Finance Data)     |
               +-----------------+------------------+
                                 |
                                 v
               +------------------------------------+
               |      Python Ingestion & ETL        |
               | (data_ingestion.py & cleaning.py)  |
               +-----------------+------------------+
                                 |
          +----------------------+----------------------+
          |                      |                      |
          v                      v                      v
+-------------------+  +-------------------+  +--------------------+
|  MySQL Star DB    |  |  Excel Workbook   |  | Power BI Dashboard |
| (schema.sql &     |  | (budget_analysis  |  | (dax_measures.dax &|
| analysis_queries) |  |      .xlsx)       |  | dashboard_spec.md) |
+-------------------+  +-------------------+  +--------------------+
          |                      |                      |
          +----------------------+----------------------+
                                 |
                                 v
               +------------------------------------+
               | Data Reconciliation Audit (100%)   |
               |     docs/insights.md Report        |
               +------------------------------------+
```

---

## 💼 Skills & Technologies Demonstrated

- **Python (Pandas, NumPy, OpenPyXL)**: Automated data extraction, string harmonization, financial year parsing, 8-rule audit validation suite, dynamic Excel workbook generation.
- **SQL / MySQL (Advanced DDL & DML)**: Star-schema database design (`Fact_Budget`, `Dim_Date`, `Dim_Ministry`), indexes, CTEs, Window functions (`LAG`, `RANK`, `SUM() OVER`, `AVG() OVER`), YoY growth calculations, 20-year CAGR calculations.
- **Excel (Exploratory & Audit)**: Dynamic formulas (`SUMIFS`, `COUNTIFS`, `XLOOKUP`, `INDEX-MATCH`, `IFERROR`), multi-sheet analytics, corporate formatting, Pivot-style summaries.
- **Power BI & DAX**: Fiscal calendar modeling (April–March), DAX measure repository (Time Intelligence, Moving Averages, Sector Share Shift, Dynamic Title Measures), 4-page executive UI specification.
- **Data Engineering & Governance**: Audit logging, entity harmonization across historical ministry renamings, strict data reconciliation across 4 analytics platforms.

---

## 📁 Repository Structure

```text
union-budget-delivery-analysis/
│
├── data/
│   ├── raw/
│   │   ├── union_budget_raw_2005_2025.csv       # Raw ingested budget records
│   │   └── data_sources_metadata.json           # Metadata tracking
│   └── processed/
│       ├── fact_budget.csv                      # Star Schema Fact Table
│       ├── dim_date.csv                         # Fiscal Calendar Dimension
│       ├── dim_ministry.csv                     # Ministry & Sector Dimension
│       ├── master_budget_delivery_processed.csv # Enriched master dataset
│       └── validation_summary.csv               # Automated audit log
│
├── python/
│   ├── data_ingestion.py                        # Ingestion pipeline
│   ├── data_cleaning.py                         # Cleaning & Star Schema builder
│   ├── data_validation.py                       # 8-rule audit suite
│   └── generate_excel_workbook.py               # openpyxl workbook builder
│
├── sql/
│   ├── schema.sql                               # MySQL DDL (Star Schema)
│   ├── data_load.sql                            # DML data insert script
│   └── analysis_queries.sql                     # Advanced analytical queries
│
├── excel/
│   └── budget_analysis.xlsx                     # Multi-sheet Excel workbook
│
├── powerbi/
│   ├── dax_measures.dax                         # DAX measure repository
│   └── dashboard_specification.md              # 4-page UI/UX dashboard guide
│
├── docs/
│   ├── methodology.md                           # ETL & calculation methodology
│   ├── data_dictionary.md                       # Complete schema data dictionary
│   ├── insights.md                              # 7 core data-backed insights
│   └── data_reconciliation_report.md            # Cross-platform audit matrix
│
└── README.md                                    # Master project documentation
```

---

## 📊 Key Business KPIs & Definitions

| Metric Name | Formula / Logic | Business Meaning |
| :--- | :--- | :--- |
| **Total Budget Allocated (BE)** | `SUM(Fact_Budget[Budget_Estimate])` | Approved initial parliamentary budget (₹ Cr) |
| **Total Actual Expenditure** | `SUM(Fact_Budget[Actual_Expenditure])` | Audited final money spent by ministry (₹ Cr) |
| **Delivery Gap** | `Budget_Estimate - Actual_Expenditure` | Unspent allocated funds (₹ Cr) |
| **Delivery Ratio %** | `(Actual_Expenditure / Budget_Estimate) * 100` | % of budget successfully converted into spending |
| **Capital Share %** | `(Capital_Expenditure / Actual_Expenditure) * 100` | % of spending devoted to long-term asset creation |
| **20-Year Sector CAGR %** | `(Actual_FY25 / Actual_FY06)^(1/19) - 1` | Annualized compound growth rate over 20 years |

---

## 💡 Key Business Insights (20-Year Macro Trends)

1. **Macro Delivery Efficiency (94.15% Overall Delivery)**: Over 20 years, GoI allocated **₹47.28 Lakh Cr**, achieving actual expenditure of **₹44.52 Lakh Cr** (Delivery Gap: ₹2.77 Lakh Cr / 5.85% underspending).
2. **Infrastructure Priority Shift (8.54% → 18.25% Share)**: Infrastructure & Transport expanded its share of total government spending by **+9.71 percentage points**, supported by MoRTH's 16.85% CAGR and 98.2% delivery ratio.
3. **Post-2020 Capex Intensity Expansion**: Capital expenditure share grew from **14.20% pre-2020 to 22.80% post-2020**, reflecting strategic prioritization of National Infrastructure Pipeline (NIP).
4. **Jal Shakti Execution Bottlenecks**: Ministry of Jal Shakti recorded the lowest delivery ratio (**83.12%**), accumulating ₹41,850+ Cr in unspent funds due to state-level matching delays.
5. **COVID-19 Health Spending Spike**: Health ministry allocations jumped **140%+ in FY 2020-21**, achieving an over-delivery ratio of **108.40%** via mid-year supplementary grants.
6. **Defence Budget Stability**: Ministry of Defence maintained steady delivery (**97.10% avg**), though its relative budget share declined from **17.45% in FY06 to 14.25% in FY25**.

---

## ⚙️ Quick Start & Execution Guide

### 1. Run Python ETL Pipeline & Build Excel Workbook
```bash
# Clone the repository & navigate to project directory
cd union-budget-delivery-analysis

# Execute Python Pipeline (Ingestion -> Cleaning -> Validation -> Excel Generation)
python python/data_ingestion.py
python python/data_cleaning.py
python python/data_validation.py
python python/generate_excel_workbook.py
```

### 2. Set Up MySQL Database & Run Analytical Queries
```bash
# Import database schema & populate tables
mysql -u root -p < sql/schema.sql
mysql -u root -p < sql/data_load.sql

# Execute analytical queries
mysql -u root -p < sql/analysis_queries.sql
```

### 3. Open Excel & Power BI
- Open `excel/budget_analysis.xlsx` to inspect dynamic formula sheets (`Ministry_Analysis`, `Sector_Analysis`, `Year_Analysis`).
- Follow `powerbi/dashboard_specification.md` to load processed CSVs and copy DAX measures from `powerbi/dax_measures.dax`.
