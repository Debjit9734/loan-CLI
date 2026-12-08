
import os
import psycopg


def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("DB_NAME", "loan_db"),
        user=os.getenv("DB_USER", "loan_user"),
        password=os.getenv("DB_PASSWORD", "loan_password")
    )


def create_table():
    query = """
    CREATE TABLE IF NOT EXISTS loans (
        loan_id VARCHAR(20) PRIMARY KEY,
        customer_name VARCHAR(100) NOT NULL,
        amount NUMERIC(12, 2) NOT NULL,
        outstanding NUMERIC(12, 2) NOT NULL
    );
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)

    print("Loans table created successfully!")


if __name__ == "__main__":
    try:
        create_table()

    except Exception as error:
        print("Database operation failed:", error)
