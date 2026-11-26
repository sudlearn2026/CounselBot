import sqlglot
from sqlglot import exp

from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL_NAME = "openai/gpt-oss-120b"

from backend.app.services.sql_retrieval import (
    get_table_schema,
    SQL_ROLE_TABLE_ACCESS
)


def generate_sql_query(question: str, user: dict) -> str:
    allowed_tables = SQL_ROLE_TABLE_ACCESS.get(user["role"], set())

    if not allowed_tables:
        raise PermissionError(
            f"Role '{user['role']}' does not have SQL access."
        )

    schema_details = []

    for table_name in sorted(allowed_tables):
        columns = get_table_schema(table_name)

        column_details = [
            f"{column['name']} ({column['type']})"
            for column in columns
        ]

        schema_details.append(
            f"Table: {table_name}\nColumns: {', '.join(column_details)}"
        )

    schema_text = "\n\n".join(schema_details)

    prompt = f"""
You are a SQL query generator for CounselBot, a secure legal
document and database assistant.

Generate a SQLite SELECT query to answer the user's question.

USER ROLE:
{user['role']}

AUTHORIZED DATABASE SCHEMA:
{schema_text}

USER QUESTION:
{question}

RULES:
1. Generate only SELECT queries.
2. Use only the tables and columns provided in the schema.
3. Never use INSERT, UPDATE, DELETE, DROP, ALTER, or other write operations.
4. Do not access unauthorized tables.
5. Do not generate multiple SQL statements.
6. Return only the SQL query without Markdown formatting.
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "Generate safe, read-only SQLite queries."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()
def validate_sql_query(sql_query: str, user: dict) -> str:
    allowed_tables = SQL_ROLE_TABLE_ACCESS.get(user["role"], set())

    if not allowed_tables:
        raise PermissionError(
            f"Role '{user['role']}' does not have SQL access."
        )

    try:
        statements = sqlglot.parse(sql_query, read="sqlite")
    except Exception as exc:
        raise ValueError("Invalid SQL query.") from exc

    if len(statements) != 1 or statements[0] is None:
        raise ValueError("Only one SQL statement is allowed.")

    parsed_query = statements[0]

    if not isinstance(parsed_query, exp.Select):
        raise ValueError("Only SELECT queries are allowed.")

    # Reject SELECT statements containing write or data-changing operations.
    if any(
        isinstance(node, (exp.Insert, exp.Update, exp.Delete, exp.Drop, exp.Alter, exp.Command))
        for node in parsed_query.walk()
    ):
        raise ValueError("Unsafe SQL operation detected.")

    referenced_tables = {
        table.name.lower()
        for table in parsed_query.find_all(exp.Table)
    }

    if not referenced_tables:
        raise ValueError("Query must reference an authorized table.")

    unauthorized_tables = referenced_tables - allowed_tables

    if unauthorized_tables:
        raise PermissionError(
            f"Unauthorized table access: {', '.join(sorted(unauthorized_tables))}"
        )

    return parsed_query.sql(dialect="sqlite")

from backend.app.services.sql_retrieval import execute_secure_sql


def ask_sql_question(question: str, user: dict) -> dict:
    # Step 1: Generate SQL using Groq
    generated_sql = generate_sql_query(question, user)

    # Step 2: Validate the generated SQL
    validated_sql = validate_sql_query(generated_sql, user)

    # Step 3: Execute through the secure SQL layer
    records = execute_secure_sql(validated_sql, user)

    # Step 4: Return SQL and database results
    return {
        "question": question,
        "sql": validated_sql,
        "results": records,
        "record_count": len(records)
    }