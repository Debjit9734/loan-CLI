
import csv
import logging

from pathlib import Path
from app.models import LoanInput, Loan

logger = logging.getLogger(__name__)


def load_loans(file_path: str) -> list[Loan]:

    loans = []

    with open(file_path, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:
            try:
                # Validate CSV row using Pydantic
                validated_data = LoanInput(**row)

                # Convert validated data into dataclass object
                loan = Loan(
                    loan_id=validated_data.loan_id,
                    customer_name=validated_data.customer_name,
                    amount=validated_data.amount,
                    outstanding=validated_data.outstanding
                )

                loans.append(loan)

            except Exception as error:
                logger.error(
                    "Invalid loan record %s: %s",
                    row.get("loan_id"),
                    error
                )

    return loans


def calculate_summary(loans: list[Loan]) -> dict:
    total_loans = len(loans)

    total_amount = sum(loan.amount for loan in loans)

    total_outstanding = sum(
        loan.outstanding for loan in loans
    )

    total_repaid = total_amount - total_outstanding

    return {
        "total_loans": total_loans,
        "total_amount": total_amount,
        "total_outstanding": total_outstanding,
        "total_repaid": total_repaid
    }
