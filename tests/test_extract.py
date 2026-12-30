import pandas as pd
import pytest
from src.extract import extract_transactions

def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        extract_transactions(str(tmp_path / "missing.csv"))

def test_missing_schema_columns_raises(tmp_path):
    file_path = tmp_path / "bad.csv"
    pd.DataFrame({"transaction_id":["T1"]}).to_csv(file_path, index=False)
    with pytest.raises(ValueError, match="missing columns"):
        extract_transactions(str(file_path))
