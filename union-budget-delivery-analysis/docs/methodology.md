# Technical Methodology & Engineering Documentation

**Project**: Union Budget Delivery — 20-Year Analysis (FY 2005-06 to FY 2024-25)  
**Author**: Data Analytics Team  

---

## 1. Project Overview & Business Problem

The Government of India allocates trillions of rupees annually across dozens of ministries and departments via the Union Budget. However, budget allocations (Budget Estimates / BE) often diverge from actual final spending (Actual Expenditure / Actuals) due to execution bottlenecks, mid-year reallocations, macro shocks, or administrative delays.

This project answers the primary core business question:
> **"How effectively has the Government converted budget allocations into actual expenditure, and how have spending priorities changed across ministries and sectors over time?"**

---

## 2. End-to-End Data Pipeline Architecture

```text
               +----------------------------------+
               |  Government of India Open Data  |
               | Expenditure Budget Documents &  |
               | RBI Public Finance Statistics   |
               +----------------+-----------------+
                                |
                                v
               +----------------------------------+
               |     Python Ingestion & ETL      |
               | (data_ingestion.py & cleaning)  |
               +----------------+-----------------+
                                |
          +---------------------+---------------------+
          |                     |                     |
          v                     v                     v
+------------------+  +------------------+  +-------------------+
|  MySQL Database  |  |  Excel Workbook  |  | Power BI Model    |
| (Star Schema DB) |  | (budget_analysis |  | (DAX Measures &   |
|  schema.sql      |  |     .xlsx)       |  | 4-Page Dashboard) |
+------------------+  +------------------+  +-------------------+
```

---

## 3. Data Ingestion & Harmonization Methodology

### 3.1 Historical Scope & Coverage
- **Time Horizon**: 20 Financial Years (**FY 2005-06 to FY 2024-25**).
- **Fiscal Calendar**: April 1 of Year $T$ to March 31 of Year $T+1$.
- **Monetary Standardization**: All monetary values (`Budget_Estimate`, `Revised_Estimate`, `Actual_Expenditure`, `Revenue_Expenditure`, `Capital_Expenditure`) are normalized to **₹ Crore** (1 Crore = 10,000,000 INR).

### 3.2 Ministry Name Harmonization Matrix
Over the 20-year period, several Indian government ministries underwent formal renaming or restructuring. The Python ETL pipeline harmonized these historical name shifts into unified analytical entities:

| Historical Raw Name (Pre-Transition) | Standardized Unified Ministry Name | Effective Year | Sector Alignment |
| :--- | :--- | :---: | :--- |
| `Ministry of Human Resource Development` | `Ministry of Education` | FY 2020-21 | Education |
| `Ministry of Water Resources, River Dev & Ganga Rejuvenation` | `Ministry of Jal Shakti` | FY 2019-20 | Water & Sanitation |
| `Ministry of Agriculture` | `Ministry of Agriculture and Farmers Welfare` | FY 2015-16 | Agriculture |
| `Ministry of Housing and Urban Poverty Alleviation` | `Ministry of Housing and Urban Affairs` | FY 2017-18 | Infrastructure & Transport |
| `Ministry of Communications and Information Tech` | `Ministry of Electronics and Information Technology` | FY 2016-17 | Science & Technology |

---

## 4. Analytical Formula Derivations

### 4.1 Delivery Ratio
$$\text{Delivery Ratio} = \frac{\text{Actual Expenditure}}{\text{Budget Estimate}}$$

### 4.2 Delivery Gap & Gap %
$$\text{Delivery Gap} = \text{Budget Estimate} - \text{Actual Expenditure}$$
$$\text{Delivery Gap \%} = \frac{\text{Budget Estimate} - \text{Actual Expenditure}}{\text{Budget Estimate}}$$

### 4.3 Year-over-Year (YoY) Growth
$$\text{Actual YoY Growth \%} = \frac{\text{Actual Expenditure}_{T} - \text{Actual Expenditure}_{T-1}}{\text{Actual Expenditure}_{T-1}}$$

### 4.4 Capital & Revenue Expenditure Shares
$$\text{Capital Share \%} = \frac{\text{Capital Expenditure}}{\text{Actual Expenditure}}$$
$$\text{Revenue Share \%} = \frac{\text{Revenue Expenditure}}{\text{Actual Expenditure}}$$

### 4.5 20-Year Sector Compound Annual Growth Rate (CAGR)
$$\text{20-Year CAGR} = \left( \frac{\text{Actual Expenditure}_{\text{FY25}}}{\text{Actual Expenditure}_{\text{FY06}}} \right)^{\frac{1}{19}} - 1$$
