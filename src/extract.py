from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {"transaction_id","transaction_date","customer_id","transaction_type","amount","currency"}

def extract_transactions(input_path):
    path = Path(input_path)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}. Generate sample data first.")
    frame = pd.read_csv(path, dtype={"transaction_id":"string"})
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(f"Input file is missing columns: {sorted(missing)}")
    return frame
