from pathlib import Path
import duckdb
from datetime import date, datetime
from decimal import Decimal
import logging


logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parents[4]

db_path = BASE_DIR / "src" / "db" / "market_data.duckdb"


def get_connection():
    """
    Create and return a connection to the DuckDB database.

    Returns:
        duckdb.DuckDBPyConnection:
            Active DuckDB connection object.

    Notes:
        The database file is located in:
        src/db/market_data.duckdb
    """
    return duckdb.connect(str(db_path))


def get_tables() -> list[str]:
    """
    Retrieve all table names available in the database.

    Returns:
        list[str]:
            List containing all table names present
            in the DuckDB database.

    Example:
        ['apple', 'amazon', 'google']
    """
    con = get_connection()

    tables = con.execute(
        """
    SHOW TABLES"""
    ).fetchall()
    logger.info("Fetching tables...")

    con.close()

    return [table[0] for table in tables]


def get_table_schema(table_name: str) -> list[dict]:
    """
    Retrieve schema information for a database table.

    Args:
        table_name (str):
            Name of the table to describe.

    Returns:
        list[dict]:
            List of dictionaries describing each column.

            Each dictionary contains:
            - column_name
            - column_type
            - null
            - key
            - default
            - extra

    Example:
        [
            {
                'column_name': 'Date',
                'column_type': 'DATE'
            },
            {
                'column_name': 'Close',
                'column_type': 'DOUBLE'
            }
        ]

    Raises:
        duckdb.Error:
            If the table does not exist.
    """
    con = get_connection()

    result = con.execute(f"""
        DESCRIBE {table_name}
    """)

    rows = result.fetchall()
    columns = [col[0] for col in result.description]
    logger.info(f"fetching {table_name} schema")

    con.close()

    return [dict(zip(columns, row)) for row in rows]


def _make_json_safe(value):

    if isinstance(value, (date, datetime)):
        return value.isoformat()

    if isinstance(value, Decimal):
        return float(value)

    return value


def get_table_sample_rows(table_name: str, limit: int = 5) -> list[dict]:
    """
    Retrieve schema and datatype information for a table.

    Use this tool ONLY when the user asks about:
    - columns
    - schema
    - datatypes
    - table structure
    - field definitions

    DO NOT use this tool for viewing actual row values
    or sample data.

    Args:
        table_name:
            Name of the table.

    Returns:
        Column metadata and datatypes.
    """

    con = get_connection()

    result = con.execute(f"""
        SELECT *
        FROM {table_name}
        LIMIT {limit}
    """)

    rows = result.fetchall()
    columns = [col[0] for col in result.description]

    logger.info(f"fetching {limit} samples for {table_name} ")

    con.close()

    formatted_rows = []

    for row in rows:
        formatted_row = {
            column: _make_json_safe(value) for column, value in zip(columns, row)
        }

        formatted_rows.append(formatted_row)

    return formatted_rows
