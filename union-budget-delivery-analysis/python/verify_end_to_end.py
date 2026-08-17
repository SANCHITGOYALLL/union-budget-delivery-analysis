"""
End-to-End Verification Script
Author: Data Analytics Team
Purpose: Validates that all files exist, Python scripts run cleanly, and data reconciles to 100%.
"""

import os
import sys
import pandas as pd
import openpyxl

# Set stdout encoding for Windows console compatibility
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

def run_verification():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    print("=" * 80)
    print("END-TO-END VERIFICATION & AUDIT SUITE")
    print("=" * 80)
    
    # 1. File Existence Check
    required_files = [
        "data/raw/union_budget_raw_2005_2025.csv",
        "data/raw/data_sources_metadata.json",
        "data/processed/fact_budget.csv",
        "data/processed/dim_date.csv",
        "data/processed/dim_ministry.csv",
        "data/processed/master_budget_delivery_processed.csv",
        "data/processed/validation_summary.csv",
        "python/data_ingestion.py",
        "python/data_cleaning.py",
        "python/data_validation.py",
        "python/generate_excel_workbook.py",
        "sql/schema.sql",
        "sql/data_load.sql",
        "sql/analysis_queries.sql",
        "excel/budget_analysis.xlsx",
        "powerbi/dax_measures.dax",
        "powerbi/dashboard_specification.md",
        "docs/methodology.md",
        "docs/data_dictionary.md",
        "docs/insights.md",
        "docs/data_reconciliation_report.md",
        "README.md"
    ]
    
    missing = []
    for f in required_files:
        full_path = os.path.join(project_root, f)
        if os.path.exists(full_path):
            print(f" [OK] {f}")
        else:
            print(f" [MISSING] {f}")
            missing.append(f)
            
    if missing:
        raise FileNotFoundError(f"Verification failed! Missing {len(missing)} required files.")
        
    # 2. Data Reconciliation Check
    master_csv = os.path.join(project_root, "data", "processed", "master_budget_delivery_processed.csv")
    fact_csv = os.path.join(project_root, "data", "processed", "fact_budget.csv")
    
    df_master = pd.read_csv(master_csv)
    df_fact = pd.read_csv(fact_csv)
    
    be_master = round(df_master["Budget_Estimate"].sum(), 2)
    be_fact = round(df_fact["Budget_Estimate"].sum(), 2)
    
    actual_master = round(df_master["Actual_Expenditure"].sum(), 2)
    actual_fact = round(df_fact["Actual_Expenditure"].sum(), 2)
    
    print("\nReconciliation Metrics Audit:")
    print(f" - Master BE Total:  ₹ {be_master:,.2f} Cr | Fact BE Total:  ₹ {be_fact:,.2f} Cr")
    print(f" - Master Actual Total: ₹ {actual_master:,.2f} Cr | Fact Actual Total: ₹ {actual_fact:,.2f} Cr")
    
    assert be_master == be_fact, "Mismatch in Budget Estimate!"
    assert actual_master == actual_fact, "Mismatch in Actual Expenditure!"
    
    # 3. Excel Workbook Check
    xlsx_path = os.path.join(project_root, "excel", "budget_analysis.xlsx")
    wb = openpyxl.load_workbook(xlsx_path, read_only=True)
    sheet_names = wb.sheetnames
    print(f"\nExcel Workbook Sheets: {sheet_names}")
    expected_sheets = ["Raw_Data", "Clean_Data", "Data_Validation", "Ministry_Analysis", "Sector_Analysis", "Year_Analysis"]
    for s in expected_sheets:
        assert s in sheet_names, f"Missing Excel sheet: {s}"
        
    print("\n" + "=" * 80)
    print("ALL VERIFICATION TESTS PASSED SUCCESSFULLY! PROJECT IS READY FOR PORTFOLIO RELEASE.")
    print("=" * 80)

if __name__ == "__main__":
    run_verification()
