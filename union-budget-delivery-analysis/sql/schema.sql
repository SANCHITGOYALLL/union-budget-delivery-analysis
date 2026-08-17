-- =============================================================================
-- MySQL Database Schema: Union Budget Delivery Analysis (FY 2005-06 to FY 2024-25)
-- Author: Data Analytics Team
-- Architecture: Star Schema (Fact_Budget, Dim_Date, Dim_Ministry)
-- =============================================================================

CREATE DATABASE IF NOT EXISTS union_budget_db;
USE union_budget_db;

-- Drop existing tables if re-initializing schema
DROP TABLE IF EXISTS Fact_Budget;
DROP TABLE IF EXISTS Dim_Ministry;
DROP TABLE IF EXISTS Dim_Date;

-- -----------------------------------------------------------------------------
-- 1. Dim_Date Table (Fiscal Calendar Dimension)
-- -----------------------------------------------------------------------------
CREATE TABLE Dim_Date (
    Date_Key INT PRIMARY KEY,
    Financial_Year VARCHAR(15) NOT NULL,
    FY_Start INT NOT NULL,
    FY_End INT NOT NULL,
    FY_Label VARCHAR(10) NOT NULL,
    Year_Number INT NOT NULL,
    INDEX idx_fy (Financial_Year),
    INDEX idx_yr (Year_Number)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- -----------------------------------------------------------------------------
-- 2. Dim_Ministry Table (Ministry & Sector Dimension)
-- -----------------------------------------------------------------------------
CREATE TABLE Dim_Ministry (
    Ministry_Key INT PRIMARY KEY,
    Ministry VARCHAR(150) NOT NULL,
    Department VARCHAR(150) NOT NULL,
    Sector VARCHAR(100) NOT NULL,
    INDEX idx_ministry (Ministry),
    INDEX idx_sector (Sector)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- -----------------------------------------------------------------------------
-- 3. Fact_Budget Table (Financial Allocations & Delivery Fact)
-- -----------------------------------------------------------------------------
CREATE TABLE Fact_Budget (
    Budget_ID INT PRIMARY KEY,
    Financial_Year_Key INT NOT NULL,
    Ministry_Key INT NOT NULL,
    Budget_Estimate DECIMAL(15, 4) NOT NULL DEFAULT 0.0000,
    Revised_Estimate DECIMAL(15, 4) NOT NULL DEFAULT 0.0000,
    Actual_Expenditure DECIMAL(15, 4) NOT NULL DEFAULT 0.0000,
    Revenue_Expenditure DECIMAL(15, 4) NOT NULL DEFAULT 0.0000,
    Capital_Expenditure DECIMAL(15, 4) NOT NULL DEFAULT 0.0000,
    Allocation_Type VARCHAR(100) NULL,
    CONSTRAINT fk_budget_date FOREIGN KEY (Financial_Year_Key) REFERENCES Dim_Date (Date_Key) ON DELETE CASCADE,
    CONSTRAINT fk_budget_ministry FOREIGN KEY (Ministry_Key) REFERENCES Dim_Ministry (Ministry_Key) ON DELETE CASCADE,
    INDEX idx_fact_fy (Financial_Year_Key),
    INDEX idx_fact_min (Ministry_Key)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
