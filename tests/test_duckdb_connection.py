from connectors.duckdb_connector import get_connection


# Verify that DuckDB can access all three marketing datasets
def test_duckdb_connection():
    conn = get_connection()

    # Retrieve all registered tables and views
    tables = conn.execute("SHOW TABLES").fetchdf()

    # Verify that all required datasets are available
    assert {"adoptions", "campaigns", "engagements"}.issubset(
        set(tables["name"])
    )

    # Close the database connection
    conn.close()

# python -m pytest tests/test_duckdb_connection.py -v   