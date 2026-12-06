
from app.services import load_loans, calculate_summary

# Load loan records
loans = load_loans("data/loans.csv")

# Calculate summary
summary = calculate_summary(loans)

# Display summary
print("\n========== LOAN SUMMARY ==========")

print("Total loans:", summary["total_loans"])

print(f"Total loan amount: ₹{summary['total_amount']:,.2f}")

print(
    f"Total outstanding: ₹{summary['total_outstanding']:,.2f}"
)

print(f"Total repaid: ₹{summary['total_repaid']:,.2f}")

print("==================================")
