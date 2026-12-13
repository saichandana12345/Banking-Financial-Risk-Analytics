
import random
from pathlib import Path
from datetime import date, timedelta

import numpy as np
import pandas as pd

# ==========================================
# BANKING FINANCIAL RISK ANALYTICS
# Synthetic Data Generation
# ==========================================

random.seed(42)
np.random.seed(42)

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
EXCEL_DIR = PROJECT_DIR / "Excel"
DOC_DIR = PROJECT_DIR / "Documentation"

EXCEL_DIR.mkdir(exist_ok=True)
DOC_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = EXCEL_DIR / "Banking_Risk_Analysis_Raw.xlsx"
ISSUE_FILE = DOC_DIR / "Data_Quality_Issues.md"

AS_OF_DATE = date(2026, 12, 10)

# ==========================================
# 1. BRANCH DETAILS - 20 RECORDS
# ==========================================

cities = [
    ("Hyderabad", "South"),
    ("Bengaluru", "South"),
    ("Chennai", "South"),
    ("Mumbai", "West"),
    ("Pune", "West"),
    ("Delhi", "North"),
    ("Jaipur", "North"),
    ("Kolkata", "East"),
    ("Bhubaneswar", "East"),
    ("Ahmedabad", "West")
]

branches = []

for i in range(1, 21):
    city, region = cities[(i - 1) % len(cities)]

    branches.append({
        "Branch_ID": f"B{i:03d}",
        "Branch_Name": f"{city} Branch {((i - 1) // 10) + 1}",
        "City": city,
        "Region": region
    })

branch_df = pd.DataFrame(branches)

# ==========================================
# 2. CUSTOMER DETAILS - 500 UNIQUE RECORDS
# ==========================================

first_names = [
    "Aarav", "Ananya", "Ishaan", "Diya", "Rohan",
    "Meera", "Arjun", "Priya", "Kiran", "Sneha",
    "Rahul", "Kavya", "Vikram", "Neha", "Aditya",
    "Pooja", "Varun", "Sana", "Manish", "Tara"
]

last_names = [
    "Sharma", "Reddy", "Patel", "Khan", "Gupta",
    "Rao", "Verma", "Das", "Mehta", "Iyer",
    "Singh", "Nair", "Joshi", "Paul", "Roy"
]

employment_types = [
    "Salaried",
    "Self-Employed",
    "Business",
    "Retired"
]

customers = []

for i in range(1, 501):

    branch = random.choice(branches)

    customers.append({
        "Customer_ID": f"C{i:04d}",
        "Customer_Name": (
            f"{random.choice(first_names)} "
            f"{random.choice(last_names)} {i}"
        ),
        "Age": random.randint(21, 65),
        "Employment_Type": random.choice(employment_types),
        "Monthly_Income": random.randint(18000, 250000),
        "City": branch["City"],
        "Branch_ID": branch["Branch_ID"]
    })

customer_df = pd.DataFrame(customers)

# ==========================================
# 3. LOAN APPLICATIONS - 700 RECORDS
# ==========================================

loan_types = ["Personal", "Home", "Vehicle"]
loan_statuses = ["Approved", "Rejected", "Pending"]

loans = []

for i in range(1, 701):

    customer = random.choice(customers)
    loan_type = random.choice(loan_types)

    if loan_type == "Personal":
        amount = random.randint(50000, 800000)
        rate = round(random.uniform(9, 18), 2)
        tenure = random.choice([12, 24, 36, 48, 60])

    elif loan_type == "Home":
        amount = random.randint(800000, 6000000)
        rate = round(random.uniform(7, 11), 2)
        tenure = random.choice([120, 180, 240, 300])

    else:
        amount = random.randint(200000, 1800000)
        rate = round(random.uniform(8, 14), 2)
        tenure = random.choice([24, 36, 48, 60, 72, 84])

    monthly_rate = rate / 1200

    emi = (
        amount * monthly_rate *
        (1 + monthly_rate) ** tenure
        / ((1 + monthly_rate) ** tenure - 1)
    )

    application_date = date(2025, 1, 1) + timedelta(
        days=random.randint(0, 700)
    )

    loans.append({
        "Loan_ID": f"L{i:04d}",
        "Customer_ID": customer["Customer_ID"],
        "Loan_Type": loan_type,
        "Loan_Amount": amount,
        "Interest_Rate": rate,
        "Loan_Tenure_Months": tenure,
        "EMI_Amount": round(emi, 2),
        "Application_Date": application_date,
        "Loan_Status": random.choices(
            loan_statuses,
            weights=[75, 15, 10]
        )[0],
        "Branch_ID": customer["Branch_ID"]
    })

loan_df = pd.DataFrame(loans)

# ==========================================
# 4. REPAYMENT HISTORY - 3000 RECORDS
# ==========================================

approved_loans = loan_df[
    loan_df["Loan_Status"] == "Approved"
].to_dict("records")

repayments = []

for i in range(1, 3001):

    loan = random.choice(approved_loans)

    due_date = AS_OF_DATE - timedelta(
        days=random.randint(-30, 400)
    )

    amount_due = round(loan["EMI_Amount"], 2)

    payment_type = random.choices(
        ["Paid", "Unpaid", "Partial"],
        weights=[65, 25, 10]
    )[0]

    if payment_type == "Paid":

        amount_paid = amount_due

        payment_date = min(
            due_date + timedelta(days=random.randint(0, 45)),
            AS_OF_DATE
        )

    elif payment_type == "Partial":

        amount_paid = round(
            amount_due * random.uniform(0.2, 0.8), 2
        )

        payment_date = min(
            due_date + timedelta(days=random.randint(0, 30)),
            AS_OF_DATE
        )

    else:

        amount_paid = 0
        payment_date = None

    if payment_type == "Paid":
        status = "Paid"

    elif payment_type == "Partial":
        status = "Partially Paid"

    elif due_date <= AS_OF_DATE:
        status = "Overdue"

    else:
        status = "Pending"

    repayments.append({
        "Repayment_ID": f"R{i:05d}",
        "Loan_ID": loan["Loan_ID"],
        "Due_Date": due_date,
        "Payment_Date": payment_date,
        "Amount_Due": amount_due,
        "Amount_Paid": amount_paid,
        "Payment_Status": status
    })

repayment_df = pd.DataFrame(repayments)

# ==========================================
# 5. INTENTIONAL DATA QUALITY ISSUES
# ==========================================

# Customer duplicate
duplicate_customer = customer_df.iloc[[10]].copy()

customer_df = pd.concat(
    [customer_df, duplicate_customer],
    ignore_index=True
)

# Missing customer values
customer_df.loc[20, "Monthly_Income"] = np.nan
customer_df.loc[35, "City"] = None

# Invalid customer ages
customer_df.loc[50, "Age"] = 17
customer_df.loc[60, "Age"] = 105

# Unusual income
customer_df.loc[70, "Monthly_Income"] = 9999999

# Inconsistent customer labels
customer_df.loc[80, "City"] = "hyderabad"
customer_df.loc[90, "Employment_Type"] = "Self Employed"

# Missing and invalid loan values
loan_df.loc[15, "Interest_Rate"] = np.nan
loan_df.loc[25, "Loan_Status"] = "APPROVED"
loan_df.loc[30, "Loan_Status"] = "Pending "
loan_df.loc[40, "Loan_Amount"] = 99999999
loan_df.loc[45, "EMI_Amount"] = -1

# Inconsistent loan dates
loan_df.loc[5, "Application_Date"] = (
    loan_df.loc[5, "Application_Date"].strftime("%d-%m-%Y")
)

loan_df.loc[10, "Application_Date"] = (
    loan_df.loc[10, "Application_Date"].strftime("%m/%d/%Y")
)

# Missing and unusual repayment values
repayment_df.loc[100, "Amount_Due"] = np.nan
repayment_df.loc[120, "Amount_Paid"] = 999999

# Inconsistent repayment status labels
repayment_df.loc[130, "Payment_Status"] = "paid"
repayment_df.loc[140, "Payment_Status"] = "Over Due"
repayment_df.loc[150, "Payment_Status"] = "Partially paid"

# Inconsistent repayment date formats
date_issues = [
    ("Due_Date", 100, "%d-%m-%Y"),
    ("Payment_Date", 110, "%m/%d/%Y"),
    ("Due_Date", 120, "%Y/%m/%d")
]

for column, row, date_format in date_issues:

    value = repayment_df.loc[row, column]

    if pd.notna(value):
        repayment_df.loc[row, column] = value.strftime(date_format)

# ==========================================
# 6. VALIDATE DATA BEFORE EXPORT
# ==========================================

assert len(customer_df) == 501
assert customer_df["Customer_ID"].nunique() == 500

assert len(loan_df) == 700
assert loan_df["Loan_ID"].nunique() == 700

assert len(repayment_df) == 3000
assert repayment_df["Repayment_ID"].nunique() == 3000

assert len(branch_df) == 20
assert branch_df["Branch_ID"].nunique() == 20

assert set(loan_df["Customer_ID"]).issubset(
    set(customer_df["Customer_ID"])
)

assert set(loan_df["Branch_ID"]).issubset(
    set(branch_df["Branch_ID"])
)

assert set(repayment_df["Loan_ID"]).issubset(
    set(loan_df["Loan_ID"])
)

# ==========================================
# 7. EXPORT ONE MULTI-SHEET EXCEL WORKBOOK
# ==========================================

with pd.ExcelWriter(
    OUTPUT_FILE,
    engine="openpyxl"
) as writer:

    customer_df.to_excel(
        writer,
        sheet_name="Customer_Details",
        index=False
    )

    loan_df.to_excel(
        writer,
        sheet_name="Loan_Applications",
        index=False
    )

    repayment_df.to_excel(
        writer,
        sheet_name="Repayment_History",
        index=False
    )

    branch_df.to_excel(
        writer,
        sheet_name="Branch_Details",
        index=False
    )

# ==========================================
# 8. DATA QUALITY ISSUE DOCUMENTATION
# ==========================================

issue_document = """
# Banking Financial Risk Analytics
## Intentional Data Quality Issues

All data in this project is fictional and generated for training.

| Dataset | Excel Row | Column | Issue |
|---|---:|---|---|
| Customer_Details | 13 and 502 | Customer_ID | Duplicate customer |
| Customer_Details | 22 | Monthly_Income | Missing value |
| Customer_Details | 37 | City | Missing value |
| Customer_Details | 52 and 62 | Age | Invalid ages |
| Customer_Details | 72 | Monthly_Income | Unusual income |
| Customer_Details | 82 | City | Inconsistent capitalization |
| Customer_Details | 92 | Employment_Type | Inconsistent label |
| Loan_Applications | 17 | Interest_Rate | Missing value |
| Loan_Applications | 27 and 32 | Loan_Status | Inconsistent labels |
| Loan_Applications | 42 | Loan_Amount | Unusual amount |
| Loan_Applications | 47 | EMI_Amount | Negative amount |
| Loan_Applications | 7 and 12 | Application_Date | Inconsistent dates |
| Repayment_History | 102 | Amount_Due | Missing amount |
| Repayment_History | 122 | Amount_Paid | Unusual payment |
| Repayment_History | 132, 142, 152 | Payment_Status | Inconsistent labels |
| Repayment_History | 102, 112, 122 | Dates | Inconsistent formats |

## Important assumptions

1. Customer IDs, Loan IDs, Repayment IDs and Branch IDs are unique
   within their respective original records.
2. One intentional duplicate customer is included.
3. Repayment records refer only to loans that were approved
   when the repayment records were generated.
4. Unpaid repayments have zero Amount_Paid and blank Payment_Date.
5. The reference date for overdue analysis is 10 December 2026.
6. Risk categories will be calculated in Excel.
7. No real customer or confidential banking information is used.

## Why the issues matter

- Missing values can distort financial calculations.
- Duplicate customers can inflate customer counts.
- Invalid ages can affect customer segmentation.
- Inconsistent dates can produce incorrect overdue calculations.
- Inconsistent status labels can split categories in dashboards.
- Unusual financial values can distort totals and averages.

These issues must be inspected and documented during Excel cleaning.
"""

ISSUE_FILE.write_text(
    issue_document.strip(),
    encoding="utf-8"
)

# ==========================================
# 9. FINAL GENERATION SUMMARY
# ==========================================

print("\n========================================")
print("BANKING FINANCIAL RISK ANALYTICS")
print("========================================")

print("Data generation completed successfully!")

print(f"Customer records: {len(customer_df)}")
print(f"Unique customers: {customer_df['Customer_ID'].nunique()}")
print(f"Loan records: {len(loan_df)}")
print(f"Repayment records: {len(repayment_df)}")
print(f"Branch records: {len(branch_df)}")

print("\nRelationship validation: PASSED")

print(f"\nRaw workbook saved at:\n{OUTPUT_FILE}")

print(f"\nIssue documentation saved at:\n{ISSUE_FILE}")

print("\n========================================")
