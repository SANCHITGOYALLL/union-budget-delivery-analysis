# Data Directory Architecture

This directory contains raw and processed data for the **20-Year Analysis of Union Budget Delivery (FY 2005-06 to FY 2024-25)**.

## Directory Structure

```text
data/
├── raw/
│   ├── union_budget_raw_2005_2025.csv    # Raw ingested Union Budget records
│   └── data_sources_metadata.json        # Metadata and provenance tracking
│
└── processed/
    ├── fact_budget.csv                   # Star Schema Fact Table (Fact_Budget)
    ├── dim_date.csv                      # Fiscal Calendar Dimension (Dim_Date)
    ├── dim_ministry.csv                  # Ministry & Sector Dimension (Dim_Ministry)
    ├── master_budget_delivery_processed.csv # Enriched analytical master dataset
    └── validation_summary.csv            # Automated data audit & quality log
```

## Key Figures & Standards
- **Monetary Unit**: ₹ Crore (1 Crore = 10 Million INR).
- **Time Period**: FY 2005-06 to FY 2024-25 (20 Financial Years).
- **Fiscal Calendar**: April 1 to March 31.
