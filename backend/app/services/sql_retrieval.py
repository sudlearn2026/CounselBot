
import sqlite3
from sqlglot import exp
from backend.app.services.metadata_loader import DATASET_ROOT


DATABASE_PATH = DATASET_ROOT / "veridian_legal.db"


ALLOWED_TABLES = {
    "contracts_register",
    "litigation_cases"
}


SQL_ROLE_TABLE_ACCESS = {
    "general_counsel": {
        "contracts_register",
        "litigation_cases"
    },
    "corporate_counsel": {
        "contracts_register"
    }
}


def get_db_connection():
    connection = sqlite3.connect(
        f"{DATABASE_PATH.as_uri()}?mode=ro",
        uri=True
    )

    connection.row_factory = sqlite3.Row

    return connection


def get_table_schema(table_name: str) -> list[dict]:
    if table_name not in ALLOWED_TABLES:
        raise ValueError("Table is not allowed.")

    connection = get_db_connection()

    try:
        cursor = connection.execute(
            f"PRAGMA table_info({table_name})"
        )

        return [
            dict(row)
            for row in cursor.fetchall()
        ]

    finally:
        connection.close()

def build_matter_filter(user: dict) -> tuple[str, list]:
    """
    Build a SQL condition that restricts records
    to the user's authorized matters.
    """

    if "*" in user["matters"]:
        return "", []

    allowed_matters = user["matters"]

    if not allowed_matters:
        return "matter_id = ?", ["NONE"]

    placeholders = ", ".join(
        ["?"] * len(allowed_matters)
    )

    condition = (
        f"(matter_id = ? OR matter_id IN ({placeholders}))"
    )

    parameters = ["NONE"] + allowed_matters

    return condition, parameters


def retrieve_sql_records(
    table_name: str,
    user: dict,
    limit: int = 50
) -> list[dict]:

    if table_name not in ALLOWED_TABLES:
        raise ValueError("Table is not allowed.")

    allowed_tables = SQL_ROLE_TABLE_ACCESS.get(user["role"], set())

    if table_name not in allowed_tables:
        raise PermissionError(
            f"Role '{user['role']}' does not have access to table '{table_name}'."
        )

    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 100:
        raise ValueError("Limit must be between 1 and 100.")

    condition, parameters = build_matter_filter(user)

    query = f"SELECT * FROM {table_name}"

    if condition:
        query += f" WHERE {condition}"

    query += " LIMIT ?"
    parameters.append(limit)

    connection = get_db_connection()

    try:
        cursor = connection.execute(query, parameters)
        return [dict(row) for row in cursor.fetchall()]
    finally:
        connection.close()

def execute_secure_sql(sql_query: str, user: dict) -> list[dict]:
    from sqlglot import parse
    from sqlglot import exp

    # 1. Check role permissions
    allowed_tables = SQL_ROLE_TABLE_ACCESS.get(user["role"], set())

    if not allowed_tables:
        raise PermissionError("Your role does not have SQL access.")

    # 2. Parse the SQL query
    try:
        statements = parse(sql_query, read="sqlite")
    except Exception as exc:
        raise ValueError("Invalid SQL query.") from exc

    if len(statements) != 1 or statements[0] is None:
        raise ValueError("Only one SQL statement is allowed.")

    query = statements[0]

    # 3. Allow only a simple SELECT query
    if not isinstance(query, exp.Select):
        raise ValueError("Only SELECT queries are allowed.")

    if len(list(query.find_all(exp.Select))) != 1:
        raise ValueError("Subqueries are not allowed.")

    if query.args.get("joins"):
        raise ValueError("JOIN operations are not allowed.")

    tables = list(query.find_all(exp.Table))

    if len(tables) != 1:
        raise ValueError("Query must reference exactly one table.")

    table = tables[0]
    table_name = table.name.lower()

    if table_name not in allowed_tables:
        raise PermissionError(
            f"Access to table '{table_name}' is not permitted."
        )

    # 4. Enforce matter-level restrictions
    if "*" not in user["matters"]:
        matter_column = exp.column(
            "matter_id",
            table=table.alias or table.name
        )

        allowed_matters = ["NONE"] + user["matters"]

        matter_condition = exp.In(
            this=matter_column,
            expressions=[
                exp.Literal.string(matter)
                for matter in allowed_matters
            ]
        )

        existing_where = query.args.get("where")

        if existing_where:
            combined_condition = exp.and_(
                existing_where.this,
                matter_condition
            )
        else:
            combined_condition = matter_condition

        query.set(
            "where",
            exp.Where(this=combined_condition)
        )

    # 5. Execute using the read-only database connection
    safe_sql = query.sql(dialect="sqlite")

    connection = get_db_connection()

    try:
        cursor = connection.execute(safe_sql)
        return [dict(row) for row in cursor.fetchall()]
    finally:
        connection.close()