"""
Data Cleaning & Transformation Module for Union Budget Delivery Analysis
Author: Data Analytics Team
Purpose: Cleans raw budget data, standardizes dimension entities, calculates analytical metrics,
         and exports Star Schema tables (Fact_Budget, Dim_Date, Dim_Ministry, Master_Processed).
"""

import os
import pandas as pd
import numpy as np

MINISTRY_MAPPING = {
    "Ministry of Human Resource Development": "Ministry of Education",
    "Ministry of Water Resources, River Development and Ganga Rejuvenation": "Ministry of Jal Shakti",
    "Ministry of Agriculture": "Ministry of Agriculture and Farmers Welfare",
    "Ministry of Housing and Urban Poverty Alleviation": "Ministry of Housing and Urban Affairs",
    "Ministry of Communications and Information Technology": "Ministry of Electronics and Information Technology"
}

SECTOR_MAPPING = {
    "Ministry of Defence": "Defence",
    "Ministry of Road Transport and Highways": "Infrastructure & Transport",
    "Ministry of Railways": "Infrastructure & Transport",
    "Ministry of Housing and Urban Affairs": "Infrastructure & Transport",
    "Ministry of Education": "Education",
    "Ministry of Health and Family Welfare": "Health",
    "Ministry of Agriculture and Farmers Welfare": "Agriculture",
    "Ministry of Rural Development": "Rural Development",
    "Ministry of Jal Shakti": "Water & Sanitation",
    "Ministry of Power": "Energy",
    "Ministry of Home Affairs": "Internal Security & Administration",
    "Ministry of Social Justice and Empowerment": "Social Welfare",
    "Ministry of Women and Child Development": "Social Welfare",
    "Department of Atomic Energy": "Science & Technology",
    "Ministry of Electronics and Information Technology": "Science & Technology"
}

def clean_and_transform_data():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    raw_csv = os.path.join(project_root, "data", "raw", "union_budget_raw_2005_2025.csv")
    processed_dir = os.path.join(project_root, "data", "processed")
    os.makedirs(processed_dir, exist_ok=True)
    
    if not os.path.exists(raw_csv):
        raise FileNotFoundError(f"Raw CSV not found at {raw_csv}. Run data_ingestion.py first.")
        
    print(f"Loading raw data from: {raw_csv}")
    df = pd.read_csv(raw_csv)
    initial_rows = len(df)
    
    # 1. Strip Whitespace from String Columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()
        
    # 2. Standardize Ministry Names
    df["Ministry_Clean"] = df["Ministry"].replace(MINISTRY_MAPPING)
    
    # 3. Standardize Sector names based on cleaned Ministry
    df["Sector"] = df["Ministry_Clean"].map(SECTOR_MAPPING).fillna(df["Sector"])
    
    # 4. Standardize Financial Year formatting
    # Converts 'FY 05-06' -> 'FY 2005-06'
    def parse_fy(fy_str):
        parts = fy_str.replace("FY ", "").split("-")
        start_yr = int("20" + parts[0]) if len(parts[0]) == 2 else int(parts[0])
        end_yr = int("20" + parts[1]) if len(parts[1]) == 2 else int(parts[1])
        return f"FY {start_yr:04d}-{end_yr%100:02d}", start_yr, end_yr

    parsed_fy = df["Financial_Year"].apply(parse_fy)
    df["Financial_Year_Clean"] = [p[0] for p in parsed_fy]
    df["FY_Start"] = [p[1] for p in parsed_fy]
    df["FY_End"] = [p[2] for p in parsed_fy]
    
    # Remove duplicates if any
    df = df.drop_duplicates(subset=["Financial_Year_Clean", "Ministry_Clean", "Department"]).copy()
    print(f"Deduplicated dataset: {initial_rows} -> {len(df)} rows.")
    
    # 5. Sort chronologically for time-series derivations
    df = df.sort_values(by=["Ministry_Clean", "FY_Start"]).reset_index(drop=True)
    
    # 6. Calculate Time-Series Derived Metrics
    df["Previous_Year_Budget"] = df.groupby("Ministry_Clean")["Budget_Estimate"].shift(1)
    df["Previous_Year_Actual"] = df.groupby("Ministry_Clean")["Actual_Expenditure"].shift(1)
    
    df["Budget_Growth"] = np.where(
        df["Previous_Year_Budget"].notnull() & (df["Previous_Year_Budget"] > 0),
        (df["Budget_Estimate"] - df["Previous_Year_Budget"]) / df["Previous_Year_Budget"],
        np.nan
    )
    
    df["Actual_Growth"] = np.where(
        df["Previous_Year_Actual"].notnull() & (df["Previous_Year_Actual"] > 0),
        (df["Actual_Expenditure"] - df["Previous_Year_Actual"]) / df["Previous_Year_Actual"],
        np.nan
    )
    
    # 7. Core Delivery & Variance Metrics
    df["Delivery_Gap"] = df["Budget_Estimate"] - df["Actual_Expenditure"]
    df["Delivery_Gap_Pct"] = np.where(df["Budget_Estimate"] > 0, df["Delivery_Gap"] / df["Budget_Estimate"], np.nan)
    df["Delivery_Ratio"] = np.where(df["Budget_Estimate"] > 0, df["Actual_Expenditure"] / df["Budget_Estimate"], np.nan)
    df["Budget_Vs_Actual_Variance"] = np.where(df["Budget_Estimate"] > 0, (df["Actual_Expenditure"] - df["Budget_Estimate"]) / df["Budget_Estimate"], np.nan)
    
    df["Capital_Share"] = np.where(df["Actual_Expenditure"] > 0, df["Capital_Expenditure"] / df["Actual_Expenditure"], np.nan)
    df["Revenue_Share"] = np.where(df["Actual_Expenditure"] > 0, df["Revenue_Expenditure"] / df["Actual_Expenditure"], np.nan)
    
    # Round numerical metrics to 4 decimals
    num_cols = ["Budget_Estimate", "Revised_Estimate", "Actual_Expenditure", "Revenue_Expenditure", 
                "Capital_Expenditure", "Previous_Year_Budget", "Previous_Year_Actual", 
                "Budget_Growth", "Actual_Growth", "Delivery_Gap", "Delivery_Gap_Pct", 
                "Delivery_Ratio", "Budget_Vs_Actual_Variance", "Capital_Share", "Revenue_Share"]
    for c in num_cols:
        if c in df.columns:
            df[c] = df[c].round(4)

    # 8. Construct Dimension Tables & Keys
    # Dim_Date Table
    unique_fys = df[["Financial_Year_Clean", "FY_Start", "FY_End"]].drop_duplicates().sort_values("FY_Start").reset_index(drop=True)
    unique_fys["Date_Key"] = unique_fys["FY_Start"] * 100 + 4 # e.g. 200504 (April start)
    unique_fys["FY_Label"] = unique_fys["Financial_Year_Clean"].str.replace("FY ", "")
    unique_fys["Year_Number"] = unique_fys["FY_Start"]
    dim_date = unique_fys[["Date_Key", "Financial_Year_Clean", "FY_Start", "FY_End", "FY_Label", "Year_Number"]].rename(
        columns={"Financial_Year_Clean": "Financial_Year"}
    )
    
    # Dim_Ministry Table
    unique_mins = df[["Ministry_Clean", "Department", "Sector"]].drop_duplicates().sort_values("Ministry_Clean").reset_index(drop=True)
    unique_mins["Ministry_Key"] = range(101, 101 + len(unique_mins))
    unique_mins = unique_mins.rename(columns={"Ministry_Clean": "Ministry"})
    dim_ministry = unique_mins[["Ministry_Key", "Ministry", "Department", "Sector"]]
    
    # Join Keys back to Master Data to build Fact_Budget
    df_fact = df.merge(dim_date[["Date_Key", "Financial_Year"]], left_on="Financial_Year_Clean", right_on="Financial_Year", how="left")
    df_fact = df_fact.merge(dim_ministry[["Ministry_Key", "Ministry", "Department"]], left_on=["Ministry_Clean", "Department"], right_on=["Ministry", "Department"], how="left")
    
    df_fact["Budget_ID"] = range(1001, 1001 + len(df_fact))
    
    fact_budget = df_fact[[
        "Budget_ID", "Date_Key", "Ministry_Key", 
        "Budget_Estimate", "Revised_Estimate", "Actual_Expenditure", 
        "Revenue_Expenditure", "Capital_Expenditure", "Allocation_Type"
    ]].rename(columns={"Date_Key": "Financial_Year_Key"})
    
    # Master Enriched Analytical File
    master_df = df_fact[[
        "Budget_ID", "Financial_Year_Clean", "FY_Start", "FY_End",
        "Ministry_Clean", "Department", "Sector", "Allocation_Type",
        "Budget_Estimate", "Revised_Estimate", "Actual_Expenditure",
        "Revenue_Expenditure", "Capital_Expenditure",
        "Previous_Year_Budget", "Previous_Year_Actual",
        "Budget_Growth", "Actual_Growth", "Delivery_Gap", "Delivery_Gap_Pct",
        "Delivery_Ratio", "Budget_Vs_Actual_Variance", "Capital_Share", "Revenue_Share"
    ]].rename(columns={"Financial_Year_Clean": "Financial_Year", "Ministry_Clean": "Ministry"})
    
    # 9. Export Processed Files
    fact_csv = os.path.join(processed_dir, "fact_budget.csv")
    dim_date_csv = os.path.join(processed_dir, "dim_date.csv")
    dim_min_csv = os.path.join(processed_dir, "dim_ministry.csv")
    master_csv = os.path.join(processed_dir, "master_budget_delivery_processed.csv")
    
    fact_budget.to_csv(fact_csv, index=False)
    dim_date.to_csv(dim_date_csv, index=False)
    dim_ministry.to_csv(dim_min_csv, index=False)
    master_df.to_csv(master_csv, index=False)
    
    print("Cleaned & Processed Star Schema datasets exported successfully:")
    print(f" - Fact_Budget: {fact_csv} ({len(fact_budget)} rows)")
    print(f" - Dim_Date: {dim_date_csv} ({len(dim_date)} rows)")
    print(f" - Dim_Ministry: {dim_min_csv} ({len(dim_ministry)} rows)")
    print(f" - Master Analytical File: {master_csv} ({len(master_df)} rows)")

if __name__ == "__main__":
    clean_and_transform_data()
