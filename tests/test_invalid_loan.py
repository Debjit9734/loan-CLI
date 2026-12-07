
from pydantic import ValidationError
from app.models import LoanInput


def test_invalid_loan_amount():
    try:
        LoanInput(
            loan_id="L006",
            customer_name="Test User",
            amount=-1000,
            outstanding=500
        )
    except ValidationError:
        print("PASS: Negative loan amount rejected")
    else:
        raise AssertionError("Negative loan amount was accepted")


def test_outstanding_exceeds_amount():
    try:
        LoanInput(
            loan_id="L007",
            customer_name="Test User",
            amount=1000,
            outstanding=1500
        )
    except ValidationError:
        print("PASS: Excess outstanding amount rejected")
    else:
        raise AssertionError("Invalid outstanding amount was accepted")


if __name__ == "__main__":
    test_invalid_loan_amount()
    test_outstanding_exceeds_amount()
