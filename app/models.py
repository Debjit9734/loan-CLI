
from dataclasses import dataclass
from pydantic import BaseModel, Field, model_validator


class LoanInput(BaseModel):
    loan_id: str
    customer_name: str
    amount: float = Field(gt=0)
    outstanding: float = Field(ge=0)

    @model_validator(mode="after")
    def validate_outstanding(self):
        if self.outstanding > self.amount:
            raise ValueError("Outstanding cannot exceed loan amount")
        return self


@dataclass
class Loan:
    loan_id: str
    customer_name: str
    amount: float
    outstanding: float
