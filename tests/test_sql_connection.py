
from backend.app.services.sql_retrieval import (
    get_db_connection,
    get_table_schema
)

print("DATABASE CONNECTION TEST")

connection = get_db_connection()

try:
    print("Database connection successful!")

    for table in ["contracts_register", "litigation_cases"]:
        print(f"\nSchema: {table}")

        for column in get_table_schema(table):
            print(column["name"], "-", column["type"])

finally:
    connection.close()
