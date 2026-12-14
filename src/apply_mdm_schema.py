
from pathlib import Path
import sqlite3

project_root = Path(__file__).resolve().parents[1]

sql_file = project_root / "sql" / "02_mdm_authority_provenance.sql"
database_file = project_root / "data" / "enterprise_mdm.db"

if not sql_file.exists():
    raise FileNotFoundError(f"SQL schema not found: {sql_file}")

database_file.parent.mkdir(parents=True, exist_ok=True)

with sqlite3.connect(database_file) as connection:
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(
        sql_file.read_text(encoding="utf-8")
    )

    tables = connection.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
    """).fetchall()

print("MDM schema created successfully.")
print("Database:", database_file)

for table in tables:
    print("Table:", table[0])
