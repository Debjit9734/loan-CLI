
from app.models import LoanInput, Loan

loan_data = LoanInput(
    loan_id="L001",
    customer_name="Rahul",
    amount=100000,
    outstanding=75000
)

print(loan_data)

loan = Loan(
    loan_id=loan_data.loan_id,
    customer_name=loan_data.customer_name,
    amount=loan_data.amount,
    outstanding=loan_data.outstanding
)

print(loan)
