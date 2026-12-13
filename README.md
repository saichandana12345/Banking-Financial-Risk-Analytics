# Banking & Financial Risk Analytics Platform

## Project Overview
The Banking & Financial Risk Analytics Platform is a data analytics project that uses synthetic banking data to analyse customer information, loan portfolios, repayments, outstanding amounts and financial risk.

The project demonstrates Python-based data generation, Excel data cleaning and transformation, Power BI dashboard development, and GitHub version control.

## Business Problem
Banks need to monitor loan portfolios, repayment performance and overdue accounts to understand financial risk. This project creates a consolidated analytical view to help identify areas that may require further investigation.

## Technologies Used
- Python – Synthetic banking data generation.
- Microsoft Excel – Data cleaning and transformation.
- Power BI – Data modelling, DAX measures and interactive dashboards.
- Git and GitHub – Version control and project documentation.
- Generative AI – Learning and project-support technology.

## Dataset Description
The Excel workbooks contain four sheets:

| Sheet | Description |
|---|---|
| Customer_Details | Customer IDs, names, age, city, employment type, income and branch. |
| Loan_Applications | Loan IDs, customer IDs, loan types, amounts, interest rates, tenure, EMI and loan status. |
| Repayment_History | Repayment dates, amounts paid, outstanding amounts, payment status and overdue information. |
| Branch_Details | Branch IDs, branch names and locations. |

The datasets contain synthetic records created for this project.

## Project Structure
```text
Banking_Financial_Risk_Analytics/
├── Python/
│   └── generate_banking_data.py
├── Excel/
│   ├── Banking_Risk_Analysis_Raw.xlsx
│   └── Banking_Risk_Analysis_Final.xlsx
├── PowerBI/
│   └── Banking_Risk_Dashboard.pbix
├── Documentation/
│   ├── Project_Requirements.md
│   └── Business_Insights.md
└── README.md
```

## How to Generate the Data
1. Install Python.
2. Open the project folder in VS Code.
3. Install the required Python packages:
   `pip install pandas numpy openpyxl`
4. Run the program from the project root:
   `python Python/generate_banking_data.py`
5. The raw Excel workbook will be generated in the Excel folder.

## Excel Cleaning and Transformation
The raw workbook was inspected and cleaned to improve data quality. The cleaning work included:
- Checking and removing duplicate customer records.
- Identifying missing and inconsistent values.
- Checking invalid loan amounts and other unusual values.
- Reviewing repayment amounts and payment statuses.
- Preparing the cleaned workbook for Power BI analysis.

The cleaned workbook is `Excel/Banking_Risk_Analysis_Final.xlsx`.

## Power BI Dashboard
The Power BI report contains three pages:

### Page 1 – Executive Financial Overview
Provides an overall view of customers, loans, loan amounts, outstanding amounts, repayments and overdue performance.

### Page 2 – Loan Portfolio Analysis
Analyses loan categories, branches, cities, employment types and outstanding amounts.

### Page 3 – Repayment and Risk Analysis
Analyses monthly repayment trends, overdue accounts, risk categories and loan category risk, with interactive filters.

## Key KPIs
- Total Customers: 500
- Total Loans: 700
- Total Loan Amount: Approximately ₹1 billion
- Total Outstanding Amount: Approximately ₹43.94 million
- Total Repayments Received: Approximately ₹43.27 million
- Average Loan Amount: Approximately ₹1.95 million
- Overdue Account Count: 393
- Overdue Account Percentage: 56.14%
- High Risk Account Count: 54

## Business Insights
The dashboard highlights overdue accounts, outstanding amounts and high-risk accounts that may require further investigation. Refer to `Documentation/Business_Insights.md` for the observations and recommendations.

## Limitations
This project uses synthetic data for educational and analytical purposes. Risk categories are simplified indicators and should not be treated as actual credit decisions or predictions.

## Dashboard Screenshots
Add screenshots of the three Power BI report pages here when available.

## Disclaimer
All customer and financial records in this project are fictional. No real customer information or confidential banking data is used.

## How to Use the Power BI Dashboard

1. Open `PowerBI/Banking_Risk_Dashboard.pbix` using Power BI Desktop.
2. Review the Executive Financial Overview page for overall banking KPIs.
3. Open Loan Portfolio Analysis to compare loan categories, branches, cities and employment types.
4. Open Repayment and Risk Analysis to review repayment trends, overdue accounts and risk categories.
5. Use the slicers to filter the report and explore the data.