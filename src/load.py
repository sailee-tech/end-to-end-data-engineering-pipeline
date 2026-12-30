import sqlite3
from pathlib import Path

def load_to_sqlite(frame, database_path, table_name="transactions"):
    path = Path(database_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as conn:
        frame.to_sql(table_name, conn, if_exists="replace", index=False)
