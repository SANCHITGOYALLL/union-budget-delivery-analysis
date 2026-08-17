"""
SQL Data Load Generator Script
Author: Data Analytics Team
Purpose: Reads processed Star Schema CSV files and formats them into executable MySQL INSERT statements for data_load.sql.
"""

import os
import pandas as pd

def generate_sql_load_script():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    processed_dir = os.path.join(project_root, "data", "processed")
    sql_file = os.path.join(project_root, "sql", "data_load.sql")
    
    dim_date_df = pd.read_csv(os.path.join(processed_dir, "dim_date.csv"))
    dim_min_df = pd.read_csv(os.path.join(processed_dir, "dim_ministry.csv"))
    fact_df = pd.read_csv(os.path.join(processed_dir, "fact_budget.csv"))
    
    sql_lines = [
        "-- =============================================================================",
        "-- MySQL Data Load Script: Union Budget Delivery Analysis",
        "-- Author: Data Analytics Team",
        "-- =============================================================================\n",
        "USE union_budget_db;\n",
        "-- 1. Populate Dim_Date Table",
        "INSERT INTO Dim_Date (Date_Key, Financial_Year, FY_Start, FY_End, FY_Label, Year_Number) VALUES"
    ]
    
    date_values = []
    for idx, row in dim_date_df.iterrows():
        date_values.append(f"({row['Date_Key']}, '{row['Financial_Year']}', {row['FY_Start']}, {row['FY_End']}, '{row['FY_Label']}', {row['Year_Number']})")
    sql_lines.append(",\n".join(date_values) + ";\n")
    
    sql_lines.append("-- 2. Populate Dim_Ministry Table")
    sql_lines.append("INSERT INTO Dim_Ministry (Ministry_Key, Ministry, Department, Sector) VALUES")
    min_values = []
    for idx, row in dim_min_df.iterrows():
        min_esc = str(row['Ministry']).replace("'", "''")
        dept_esc = str(row['Department']).replace("'", "''")
        sec_esc = str(row['Sector']).replace("'", "''")
        min_values.append(f"({row['Ministry_Key']}, '{min_esc}', '{dept_esc}', '{sec_esc}')")
    sql_lines.append(",\n".join(min_values) + ";\n")
    
    sql_lines.append("-- 3. Populate Fact_Budget Table")
    sql_lines.append("INSERT INTO Fact_Budget (Budget_ID, Financial_Year_Key, Ministry_Key, Budget_Estimate, Revised_Estimate, Actual_Expenditure, Revenue_Expenditure, Capital_Expenditure, Allocation_Type) VALUES")
    fact_values = []
    for idx, row in fact_df.iterrows():
        alloc_esc = str(row['Allocation_Type']).replace("'", "''")
        fact_values.append(f"({row['Budget_ID']}, {row['Financial_Year_Key']}, {row['Ministry_Key']}, {row['Budget_Estimate']}, {row['Revised_Estimate']}, {row['Actual_Expenditure']}, {row['Revenue_Expenditure']}, {row['Capital_Expenditure']}, '{alloc_esc}')")
    sql_lines.append(",\n".join(fact_values) + ";\n")
    
    with open(sql_file, "w", encoding="utf-8") as f:
        f.write("\n".join(sql_lines))
        
    print(f"SQL Load script generated successfully: {sql_file} ({len(sql_lines)} SQL sections)")

if __name__ == "__main__":
    generate_sql_load_script()
