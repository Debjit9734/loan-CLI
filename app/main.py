
import argparse
from pathlib import Path

from app.services import load_loans, calculate_summary


def main():
    # Find the project root directory
    project_root = Path(__file__).resolve().parent.parent

    # Configure command-line arguments
    parser = argparse.ArgumentParser(
        description="Loan CSV Analyzer - Generate a loan summary"
    )

    parser.add_argument(
        "--file",
        default=str(project_root / "data" / "loans.csv"),
        help="Path to the loan CSV file"
    )

    args = parser.parse_args()
    file_path = Path(args.file)

    try:
        # Load loan records
        loans = load_loans(str(file_path))

        if not loans:
            print("No valid loan records found.")
            return

        # Calculate summary
        summary = calculate_summary(loans)

        # Display results
        print("\n========== LOAN SUMMARY ==========")
        print(f"Total loans: {summary['total_loans']}")
        print(f"Total loan amount: ₹{summary['total_amount']:,.2f}")
        print(f"Total outstanding: ₹{summary['total_outstanding']:,.2f}")
        print(f"Total repaid: ₹{summary['total_repaid']:,.2f}")
        print("==================================")

    except FileNotFoundError:
        print(f"Error: CSV file not found: {file_path}")

    except PermissionError:
        print(f"Error: Permission denied while reading: {file_path}")


if __name__ == "__main__":
    main()
