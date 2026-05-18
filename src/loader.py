import duckdb
from pathlib import Path
import logging

logging.basicConfig(
    level=logging.INFO,
)

logger = logging.getLogger(__name__)


def main():
    # create db folder if not exists
    Path("src/db/").mkdir(parents=True, exist_ok=True)

    con = duckdb.connect("src/db/market_data.duckdb")

    csv_files = {
        "amazon": "data/raw/Amazon.csv",
        "apple": "data/raw/Apple.csv",
        "facebook": "data/raw/Facebook.csv",
        "google": "data/raw/Google.csv",
        "netflix": "data/raw/Netflix.csv",
    }

    for table_name, file_path in csv_files.items():
        logger.info(f"Loading {table_name}...")

        con.execute(f"""
            CREATE OR REPLACE TABLE {table_name} AS
            SELECT *
            FROM read_csv_auto('{file_path}')
        """)
    logger.info("Data loaded successfully")

    con.close()


if __name__ == "__main__":
    main()

