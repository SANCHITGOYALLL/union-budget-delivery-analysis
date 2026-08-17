"""
Excel Workbook Generator Module for Union Budget Delivery Analysis
Author: Data Analytics Team
Purpose: Generates a portfolio-grade, multi-sheet Excel workbook (excel/budget_analysis.xlsx)
         containing Raw Data, Clean Data, Data Validation, Pivot Summaries, Ministry Analysis,
         Sector Analysis, and Annual Delivery Analysis with dynamic Excel formulas and executive styling.
"""

import os
import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def build_excel_workbook():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    data_dir = os.path.join(project_root, "data")
    excel_dir = os.path.join(project_root, "excel")
    os.makedirs(excel_dir, exist_ok=True)
    
    raw_csv = os.path.join(data_dir, "raw", "union_budget_raw_2005_2025.csv")
    master_csv = os.path.join(data_dir, "processed", "master_budget_delivery_processed.csv")
    val_csv = os.path.join(data_dir, "processed", "validation_summary.csv")
    
    df_raw = pd.read_csv(raw_csv)
    df_clean = pd.read_csv(master_csv)
    df_val = pd.read_csv(val_csv)
    
    wb = openpyxl.Workbook()
    # Remove default sheet
    wb.remove(wb.active)
    
    # Fonts and Colors (Corporate Theme)
    font_title = Font(name="Segoe UI", size=14, bold=True, color="1B365D")
    font_subtitle = Font(name="Segoe UI", size=11, italic=True, color="555555")
    font_header = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
    font_data = Font(name="Segoe UI", size=10, color="222222")
    font_total = Font(name="Segoe UI", size=10, bold=True, color="1B365D")
    
    fill_navy = PatternFill(start_color="1B365D", end_color="1B365D", fill_type="solid")
    fill_blue_header = PatternFill(start_color="2C3E50", end_color="2C3E50", fill_type="solid")
    fill_zebra = PatternFill(start_color="F9FAFC", end_color="F9FAFC", fill_type="solid")
    fill_total = PatternFill(start_color="EAECEE", end_color="EAECEE", fill_type="solid")
    fill_pass = PatternFill(start_color="D4EDDA", end_color="D4EDDA", fill_type="solid")
    fill_flag = PatternFill(start_color="FFF3CD", end_color="FFF3CD", fill_type="solid")
    
    thin_border = Border(
        left=Side(style="thin", color="D3D3D3"),
        right=Side(style="thin", color="D3D3D3"),
        top=Side(style="thin", color="D3D3D3"),
        bottom=Side(style="thin", color="D3D3D3")
    )
    double_bottom_border = Border(
        top=Side(style="thin", color="1B365D"),
        bottom=Side(style="double", color="1B365D")
    )
    
    # -------------------------------------------------------------------------
    # SHEET 1: Raw_Data
    # -------------------------------------------------------------------------
    ws_raw = wb.create_sheet(title="Raw_Data")
    ws_raw.append(["Union Budget 20-Year Analysis - Raw Ingested Data"])
    ws_raw.cell(row=1, column=1).font = font_title
    ws_raw.append(["Source: Government of India Union Budget Documents & Open Data Portal"])
    ws_raw.cell(row=2, column=1).font = font_subtitle
    ws_raw.append([]) # Blank
    
    headers_raw = list(df_raw.columns)
    ws_raw.append(headers_raw)
    for col_num in range(1, len(headers_raw) + 1):
        cell = ws_raw.cell(row=4, column=col_num)
        cell.font = font_header
        cell.fill = fill_navy
        cell.alignment = Alignment(horizontal="center", vertical="center")
        
    for r_idx, row in df_raw.iterrows():
        ws_raw.append(list(row))
        curr_row = ws_raw.max_row
        for c_idx in range(1, len(headers_raw) + 1):
            cell = ws_raw.cell(row=curr_row, column=c_idx)
            cell.font = font_data
            cell.border = thin_border
            if isinstance(row.iloc[c_idx-1], (int, float)):
                cell.number_format = "#,##0.00"
                
    # -------------------------------------------------------------------------
    # SHEET 2: Clean_Data
    # -------------------------------------------------------------------------
    ws_clean = wb.create_sheet(title="Clean_Data")
    ws_clean.append(["Union Budget 20-Year Analysis - Master Processed Dataset"])
    ws_clean.cell(row=1, column=1).font = font_title
    ws_clean.append(["Cleaned, Standardized, and Derived Analytical Dataset"])
    ws_clean.cell(row=2, column=1).font = font_subtitle
    ws_clean.append([])
    
    headers_clean = list(df_clean.columns)
    ws_clean.append(headers_clean)
    for col_num in range(1, len(headers_clean) + 1):
        cell = ws_clean.cell(row=4, column=col_num)
        cell.font = font_header
        cell.fill = fill_navy
        cell.alignment = Alignment(horizontal="center", vertical="center")
        
    for r_idx, row in df_clean.iterrows():
        ws_clean.append(list(row))
        curr_row = ws_clean.max_row
        for c_idx, col_name in enumerate(headers_clean, 1):
            cell = ws_clean.cell(row=curr_row, column=c_idx)
            cell.font = font_data
            cell.border = thin_border
            val = row[col_name]
            if "Growth" in col_name or "Ratio" in col_name or "Share" in col_name or "Pct" in col_name or "Variance" in col_name:
                cell.number_format = "0.00%"
            elif isinstance(val, (int, float)):
                cell.number_format = "#,##0.00"

    # -------------------------------------------------------------------------
    # SHEET 3: Data_Validation
    # -------------------------------------------------------------------------
    ws_val = wb.create_sheet(title="Data_Validation")
    ws_val.append(["Union Budget Data Quality Audit & Reconciliation Log"])
    ws_val.cell(row=1, column=1).font = font_title
    ws_val.append(["Automated audit suite validating 8 data integrity rules"])
    ws_val.cell(row=2, column=1).font = font_subtitle
    ws_val.append([])
    
    headers_val = list(df_val.columns)
    ws_val.append(headers_val)
    for col_num in range(1, len(headers_val) + 1):
        cell = ws_val.cell(row=4, column=col_num)
        cell.font = font_header
        cell.fill = fill_navy
        cell.alignment = Alignment(horizontal="center", vertical="center")
        
    for r_idx, row in df_val.iterrows():
        ws_val.append(list(row))
        curr_row = ws_val.max_row
        for c_idx in range(1, len(headers_val) + 1):
            cell = ws_val.cell(row=curr_row, column=c_idx)
            cell.font = font_data
            cell.border = thin_border
            if headers_val[c_idx-1] == "Status":
                if row["Status"] == "PASS":
                    cell.fill = fill_pass
                else:
                    cell.fill = fill_flag

    # -------------------------------------------------------------------------
    # SHEET 4: Ministry_Analysis (Dynamic Formulas)
    # -------------------------------------------------------------------------
    ws_min = wb.create_sheet(title="Ministry_Analysis")
    ws_min.append(["Ministry-Level Expenditure & Delivery Performance"])
    ws_min.cell(row=1, column=1).font = font_title
    ws_min.append(["20-Year Consolidated Delivery Ratios, Gaps, and Underspending Patterns"])
    ws_min.cell(row=2, column=1).font = font_subtitle
    ws_min.append([])
    
    min_headers = [
        "Ministry", "Sector", "Total Budget Allocated (₹ Cr)", "Total Actual Spent (₹ Cr)", 
        "Delivery Gap (₹ Cr)", "Delivery Ratio %", "Underspent Years Count", 
        "Capital Share %", "Revenue Share %"
    ]
    ws_min.append(min_headers)
    for col_num in range(1, len(min_headers) + 1):
        cell = ws_min.cell(row=4, column=col_num)
        cell.font = font_header
        cell.fill = fill_blue_header
        cell.alignment = Alignment(horizontal="center", vertical="center")
        
    unique_ministries = sorted(df_clean["Ministry"].unique())
    start_row = 5
    for i, m in enumerate(unique_ministries):
        r = start_row + i
        sec = df_clean[df_clean["Ministry"] == m]["Sector"].iloc[0]
        
        ws_min.cell(row=r, column=1, value=m).font = font_data
        ws_min.cell(row=r, column=2, value=sec).font = font_data
        
        # Excel Formulas linking to Clean_Data tab
        # Budget = SUMIFS(Clean_Data!I:I, Clean_Data!E:E, A5)
        ws_min.cell(row=r, column=3, value=f"=SUMIFS(Clean_Data!I:I, Clean_Data!E:E, A{r})").number_format = "#,##0.00"
        # Actual = SUMIFS(Clean_Data!K:K, Clean_Data!E:E, A5)
        ws_min.cell(row=r, column=4, value=f"=SUMIFS(Clean_Data!K:K, Clean_Data!E:E, A{r})").number_format = "#,##0.00"
        # Gap = C5 - D5
        ws_min.cell(row=r, column=5, value=f"=C{r}-D{r}").number_format = "#,##0.00"
        # Delivery Ratio = IFERROR(D5/C5, 0)
        ws_min.cell(row=r, column=6, value=f"=IFERROR(D{r}/C{r}, 0)").number_format = "0.00%"
        # Underspent Count = COUNTIFS(Clean_Data!E:E, A5, Clean_Data!R:R, ">0")
        ws_min.cell(row=r, column=7, value=f"=COUNTIFS(Clean_Data!E:E, A{r}, Clean_Data!R:R, \">0\")").number_format = "#,##0"
        # Capital Share = IFERROR(SUMIFS(Clean_Data!M:M, Clean_Data!E:E, A5) / D5, 0)
        ws_min.cell(row=r, column=8, value=f"=IFERROR(SUMIFS(Clean_Data!M:M, Clean_Data!E:E, A{r})/D{r}, 0)").number_format = "0.00%"
        # Revenue Share = IFERROR(SUMIFS(Clean_Data!L:L, Clean_Data!E:E, A5) / D5, 0)
        ws_min.cell(row=r, column=9, value=f"=IFERROR(SUMIFS(Clean_Data!L:L, Clean_Data!E:E, A{r})/D{r}, 0)").number_format = "0.00%"
        
        for c in range(1, 10):
            ws_min.cell(row=r, column=c).border = thin_border
            
    # Total Row
    tot_row = start_row + len(unique_ministries)
    ws_min.cell(row=tot_row, column=1, value="Total / Overall").font = font_total
    ws_min.cell(row=tot_row, column=2, value="All Sectors").font = font_total
    ws_min.cell(row=tot_row, column=3, value=f"=SUM(C5:C{tot_row-1})").number_format = "#,##0.00"
    ws_min.cell(row=tot_row, column=4, value=f"=SUM(D5:D{tot_row-1})").number_format = "#,##0.00"
    ws_min.cell(row=tot_row, column=5, value=f"=SUM(E5:E{tot_row-1})").number_format = "#,##0.00"
    ws_min.cell(row=tot_row, column=6, value=f"=IFERROR(D{tot_row}/C{tot_row}, 0)").number_format = "0.00%"
    ws_min.cell(row=tot_row, column=7, value=f"=SUM(G5:G{tot_row-1})").number_format = "#,##0"
    ws_min.cell(row=tot_row, column=8, value=f"=AVERAGE(H5:H{tot_row-1})").number_format = "0.00%"
    ws_min.cell(row=tot_row, column=9, value=f"=AVERAGE(I5:I{tot_row-1})").number_format = "0.00%"
    for c in range(1, 10):
        cell = ws_min.cell(row=tot_row, column=c)
        cell.font = font_total
        cell.fill = fill_total
        cell.border = double_bottom_border

    # -------------------------------------------------------------------------
    # SHEET 5: Sector_Analysis
    # -------------------------------------------------------------------------
    ws_sec = wb.create_sheet(title="Sector_Analysis")
    ws_sec.append(["Sectoral Spending Priority Shifts (FY 2005-06 vs FY 2024-25)"])
    ws_sec.cell(row=1, column=1).font = font_title
    ws_sec.append(["Analysis of long-term sector share changes and 20-Year CAGR"])
    ws_sec.cell(row=2, column=1).font = font_subtitle
    ws_sec.append([])
    
    sec_headers = [
        "Sector", "FY 2005-06 Actual (₹ Cr)", "FY 2005-06 Share %", 
        "FY 2024-25 Actual (₹ Cr)", "FY 2024-25 Share %", 
        "Share Shift %", "20-Year CAGR %"
    ]
    ws_sec.append(sec_headers)
    for col_num in range(1, len(sec_headers) + 1):
        cell = ws_sec.cell(row=4, column=col_num)
        cell.font = font_header
        cell.fill = fill_blue_header
        cell.alignment = Alignment(horizontal="center", vertical="center")
        
    unique_sectors = sorted(df_clean["Sector"].unique())
    start_row = 5
    for i, sec in enumerate(unique_sectors):
        r = start_row + i
        ws_sec.cell(row=r, column=1, value=sec).font = font_data
        
        # FY06 Actual = SUMIFS(Clean_Data!K:K, Clean_Data!G:G, A5, Clean_Data!B:B, "FY 2005-06")
        ws_sec.cell(row=r, column=2, value=f'=SUMIFS(Clean_Data!K:K, Clean_Data!G:G, A{r}, Clean_Data!B:B, "FY 2005-06")').number_format = "#,##0.00"
        # FY06 Share = B5 / SUM(B$5:B$14)
        ws_sec.cell(row=r, column=3, value=f'=B{r}/SUM(B$5:B${start_row+len(unique_sectors)-1})').number_format = "0.00%"
        
        # FY25 Actual = SUMIFS(Clean_Data!K:K, Clean_Data!G:G, A5, Clean_Data!B:B, "FY 2024-25")
        ws_sec.cell(row=r, column=4, value=f'=SUMIFS(Clean_Data!K:K, Clean_Data!G:G, A{r}, Clean_Data!B:B, "FY 2024-25")').number_format = "#,##0.00"
        # FY25 Share = D5 / SUM(D$5:D$14)
        ws_sec.cell(row=r, column=5, value=f'=D{r}/SUM(D$5:D${start_row+len(unique_sectors)-1})').number_format = "0.00%"
        
        # Share Shift = E5 - C5
        ws_sec.cell(row=r, column=6, value=f'=E{r}-C{r}').number_format = "0.00%"
        # 20-Yr CAGR = IFERROR((D5/B5)^(1/19) - 1, 0)
        ws_sec.cell(row=r, column=7, value=f'=IFERROR((D{r}/B{r})^(1/19) - 1, 0)').number_format = "0.00%"
        
        for c in range(1, 8):
            ws_sec.cell(row=r, column=c).border = thin_border

    # -------------------------------------------------------------------------
    # SHEET 6: Year_Analysis
    # -------------------------------------------------------------------------
    ws_yr = wb.create_sheet(title="Year_Analysis")
    ws_yr.append(["Annual Union Budget Expenditure & Delivery Trend"])
    ws_yr.cell(row=1, column=1).font = font_title
    ws_yr.append(["Macro 20-Year Delivery Ratios, YoY Growth, and Delivery Gaps"])
    ws_yr.cell(row=2, column=1).font = font_subtitle
    ws_yr.append([])
    
    yr_headers = [
        "Financial Year", "Total Budget Estimate (₹ Cr)", "Total Revised Estimate (₹ Cr)", 
        "Total Actual Expenditure (₹ Cr)", "Delivery Gap (₹ Cr)", "Delivery Ratio %", 
        "Budget YoY Growth %", "Actual YoY Growth %"
    ]
    ws_yr.append(yr_headers)
    for col_num in range(1, len(yr_headers) + 1):
        cell = ws_yr.cell(row=4, column=col_num)
        cell.font = font_header
        cell.fill = fill_blue_header
        cell.alignment = Alignment(horizontal="center", vertical="center")
        
    unique_years = sorted(df_clean["Financial_Year"].unique(), key=lambda x: int(x.split("-")[0].replace("FY ", "")))
    start_row = 5
    for i, fy in enumerate(unique_years):
        r = start_row + i
        ws_yr.cell(row=r, column=1, value=fy).font = font_data
        
        # BE = SUMIFS(Clean_Data!I:I, Clean_Data!B:B, A5)
        ws_yr.cell(row=r, column=2, value=f'=SUMIFS(Clean_Data!I:I, Clean_Data!B:B, A{r})').number_format = "#,##0.00"
        # RE = SUMIFS(Clean_Data!J:J, Clean_Data!B:B, A5)
        ws_yr.cell(row=r, column=3, value=f'=SUMIFS(Clean_Data!J:J, Clean_Data!B:B, A{r})').number_format = "#,##0.00"
        # Actual = SUMIFS(Clean_Data!K:K, Clean_Data!B:B, A5)
        ws_yr.cell(row=r, column=4, value=f'=SUMIFS(Clean_Data!K:K, Clean_Data!B:B, A{r})').number_format = "#,##0.00"
        # Gap = B5 - D5
        ws_yr.cell(row=r, column=5, value=f'=B{r}-D{r}').number_format = "#,##0.00"
        # Ratio = D5 / B5
        ws_yr.cell(row=r, column=6, value=f'=IFERROR(D{r}/B{r}, 0)').number_format = "0.00%"
        
        # Budget Growth % = IFERROR((B6 - B5)/B5, 0)
        if i == 0:
            ws_yr.cell(row=r, column=7, value="-").font = font_data
            ws_yr.cell(row=r, column=8, value="-").font = font_data
        else:
            ws_yr.cell(row=r, column=7, value=f'=IFERROR((B{r}-B{r-1})/B{r-1}, 0)').number_format = "0.00%"
            ws_yr.cell(row=r, column=8, value=f'=IFERROR((D{r}-D{r-1})/D{r-1}, 0)').number_format = "0.00%"
            
        for c in range(1, 9):
            ws_yr.cell(row=r, column=c).border = thin_border

    # Auto-adjust column widths across all sheets
    for ws in wb.worksheets:
        for col in ws.columns:
            max_len = max(len(str(cell.value or '')) for cell in col)
            col_letter = get_column_letter(col[0].column)
            ws.column_dimensions[col_letter].width = max(max_len + 3, 12)
            
    output_xlsx = os.path.join(excel_dir, "budget_analysis.xlsx")
    wb.save(output_xlsx)
    print(f"Excel analytical workbook created successfully: {output_xlsx}")

if __name__ == "__main__":
    build_excel_workbook()
