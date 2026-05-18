import re
from pathlib import Path
from typing import Any
from datetime import date,datetime
from decimal import Decimal
import duckdb


BASE_DIR = Path(__file__).resolve().parents[4]

DB_PATH = BASE_DIR / "src" / "db" / "market_data.duckdb"

def _make_json_safe(value):

    if isinstance(value, (date, datetime)):
        return value.isoformat()

    if isinstance(value, Decimal):
        return float(value)

    return value


ALLOWED_TABLES = {
    "amazon",
    "apple",
    "facebook",
    "google",
    "netflix",
}


FORBIDDEN_KEYWORDS = {
    "insert",
    "update",
    "delete",
    "drop",
    "alter",
    "create",
    "truncate",
    "copy",
}


def validate_single_statement(sql_query: str):

    statements = [
        stmt.strip()
        for stmt in sql_query.split(";")
        if stmt.strip()
    ]

    if len(statements) > 1:
        raise ValueError(
            "Multiple SQL statements are not allowed."
        )


def validate_read_only(sql_query: str):

    normalized_query = sql_query.lower()

    for keyword in FORBIDDEN_KEYWORDS:

        if keyword in normalized_query:
            raise ValueError(
                f"Forbidden SQL operation detected: {keyword}"
            )


def validate_tables(sql_query: str):

    normalized_query = re.sub(
        r"\s+",
        " ",
        sql_query.lower()
    )

    referenced_tables = set(
        re.findall(
            r"\b(?:from|join)\s+([a-zA-Z0-9_]+)",
            normalized_query,
        )
    )

    if not referenced_tables:
        raise ValueError(
            "No valid tables detected in query."
        )

    unauthorized_tables = (
        referenced_tables - ALLOWED_TABLES
    )

    if unauthorized_tables:
        raise ValueError(
            f"Unauthorized tables detected: "
            f"{', '.join(unauthorized_tables)}"
        )


def apply_limit(sql_query: str) -> str:

    if "limit" not in sql_query.lower():
        sql_query += " LIMIT 100"

    return sql_query


def execute_duckdb_query(
    sql_query: str,
) -> dict[str, Any]:

    #remove the print statement
    # print(f'query received {sql_query}')
    

    try:

        validate_single_statement(sql_query)

        validate_read_only(sql_query)

        validate_tables(sql_query)

        sql_query = apply_limit(sql_query)

        connection = duckdb.connect(
            database=str(DB_PATH),
            
        )

        cursor = connection.execute(sql_query)

        columns = [desc[0] for desc in cursor.description]

        rows = cursor.fetchall()
        
        connection.close()

        data_payload = [
            {
                column :_make_json_safe(value)
                for column, value in zip(columns,row)
            }
            for row in rows
        ]

        return {
            "status" :"success",
            "row_count" : len(data_payload),
            "data" : data_payload,
        }
    except Exception as e:
        return {
            "status" : "error",
            "message" : str(e)
        }
