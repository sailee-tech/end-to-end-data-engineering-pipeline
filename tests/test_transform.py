import pandas as pd
from src.transform import transform_transactions

COLS = ["transaction_id","transaction_date","customer_id","transaction_type","amount","currency"]

def test_invalid_rows_are_removed_and_duplicates_deduplicated():
    raw = pd.DataFrame([
        ["A1","2026-01-01","C1","CARD",10,"AED"],
        ["A2","2026-01-02","C2","CASH",20,"AED"],
        ["A2","2026-01-02","C2","CASH",20,"AED"],
        ["A3","bad-date","C3","CARD",30,"AED"],
        ["A4","2026-01-04","C4","CARD",-1,"AED"],
    ], columns=COLS)
    clean, report = transform_transactions(raw)
    assert clean.transaction_id.tolist() == ["A1","A2"]
    assert int(report.loc[report.rule == "duplicate_transaction_id","failed_records"].iloc[0]) == 1

def test_text_fields_are_normalized():
    raw = pd.DataFrame([[" a1 ","2026-01-01"," c1 "," card ",10,"aed"]], columns=COLS)
    clean, _ = transform_transactions(raw)
    assert clean.iloc[0].transaction_id == "A1"
    assert clean.iloc[0].transaction_type == "CARD"
    assert clean.iloc[0].currency == "AED"
