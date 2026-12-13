# Banking & Financial Risk Analytics Platform

## Project Objective
Develop an AI-assisted banking financial risk analytics platform using synthetic banking data, Python, Microsoft Excel, Power BI and GitHub.

## Phase 1 – Python Data Generation
- Generate fictional banking data using Python.
- Create four datasets:
  - Customer_Details – 500 records
  - Loan_Applications – 700 records
  - Repayment_History – 3,000 records
  - Branch_Details – 20 records
- Introduce controlled data-quality issues.
- Export the datasets into Banking_Risk_Analysis_Raw.xlsx.

## Phase 2 – Excel Data Cleaning
- Identify and remove duplicate customer records.
- Handle missing and invalid values.
- Standardise dates and status labels.
- Prepare loan and repayment calculations.
- Calculate outstanding amounts and overdue days.
- Apply rule-based risk categories:
  - Low Risk: 0 overdue days
  - Medium Risk: 1–30 days
  - High Risk: 31–60 days
  - Critical Risk: More than 60 days
- Save the cleaned workbook as Banking_Risk_Analysis_Final.xlsx.

## Phase 3 – Power BI Dashboard
Import the final Excel workbook and create a data model using four tables.

Create these three report pages:

1. Executive Financial Overview
2. Loan Portfolio Analysis
3. Repayment and Risk Analysis

Create financial KPI measures:
- Total Customers
- Total Loans
- Total Loan Amount
- Total Outstanding Amount
- Total Repayments Received
- Average Loan Amount
- Overdue Account Count
- Overdue Account Percentage
- High Risk Account Count

Include interactive charts and slicers to analyse loan categories, branches, customers, repayments and risk categories.

## Phase 4 – GitHub
- Create a repository named Banking-Financial-Risk-Analytics.
- Upload the Python script, raw and final Excel workbooks, Power BI report and documentation.
- Use meaningful Git commits.
- Create a separate documentation branch.
- Raise a pull request and merge it into the main branch.
- Validate the repository and ensure no secrets, passwords, tokens or API keys are uploaded.

## Project Limitations
- All customer and financial records are synthetic.
- Risk categories are simplified analytical indicators, not official credit scores or lending decisions.
- The dashboard supports analysis and does not prove that a customer will default.