# Loan CLI – Loan CSV Analyzer

A Python command-line application that reads loan records from a CSV file, validates the data using Pydantic, and generates a summary of total loans, outstanding amounts, and repaid amounts.

## Features

- Reads loan records from CSV files.
- Validates loan data using Pydantic.
- Uses Python dataclasses to represent loan records.
- Calculates total loan amount.
- Calculates total outstanding amount.
- Calculates total repaid amount.
- Supports custom CSV file paths through command-line arguments.

## Project Structure

```text
loan-cli/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   └── logger.py
├── data/
│   └── loans.csv
├── logs/
├── tests/
│   ├── test_model.py
│   └── test_services.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or later
- Pydantic

## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd loan-cli
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## CSV Format

The input CSV file should contain these columns:

```csv
loan_id,customer_name,amount,outstanding
L001,Rahul,100000,75000
L002,Amit,200000,150000
L003,Priya,150000,50000
```

## Run the Application

Run with the default CSV file:

```bash
python -m app.main
```

Run with a custom CSV file:

```bash
python -m app.main --file data/loans.csv
```

## Run Tests

```bash
python -m tests.test_model
python -m tests.test_services
```

## Sample Output

```text
========== LOAN SUMMARY ==========
Total loans: 5
Total loan amount: ₹1,000,000.00
Total outstanding: ₹575,000.00
Total repaid: ₹425,000.00
==================================
```

## Technologies Used

- Python
- Pydantic
- Dataclasses
- CSV
- Argparse
- Logging (optional module)

## Author

Debjit Das