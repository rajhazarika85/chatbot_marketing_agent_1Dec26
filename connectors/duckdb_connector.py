from pathlib import Path

import duckdb

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def get_connection():
    conn = duckdb.connect(":memory:")

    for file in DATA_DIR.glob("*.csv"):
        conn.read_csv(str(file), header=True).create_view(file.stem)

    return conn