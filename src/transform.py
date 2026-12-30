import pandas as pd

def transform_transactions(raw):
    df = raw.copy()
    for col in ["transaction_id","customer_id","transaction_type","currency"]:
        df[col] = df[col].astype("string").str.strip().str.upper()
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    rules = {
        "missing_transaction_id": df["transaction_id"].isna() | df["transaction_id"].eq(""),
        "invalid_transaction_date": df["transaction_date"].isna(),
        "missing_customer_id": df["customer_id"].isna() | df["customer_id"].eq(""),
        "missing_transaction_type": df["transaction_type"].isna() | df["transaction_type"].eq(""),
        "invalid_amount": df["amount"].isna() | (df["amount"] <= 0),
        "missing_currency": df["currency"].isna() | df["currency"].eq(""),
    }
    invalid = pd.Series(False, index=df.index)
    report_rows = []
    for rule, mask in rules.items():
        invalid |= mask
        report_rows.append({"rule":rule,"failed_records":int(mask.sum()),"status":"PASS" if not mask.any() else "FAIL"})

    valid = df.loc[~invalid].copy()
    duplicate_mask = valid.duplicated("transaction_id", keep="first")
    duplicate_count = int(duplicate_mask.sum())
    valid = valid.loc[~duplicate_mask].copy()
    report_rows += [
        {"rule":"duplicate_transaction_id","failed_records":duplicate_count,"status":"PASS" if duplicate_count == 0 else "FAIL"},
        {"rule":"records_received","failed_records":len(raw),"status":"INFO"},
        {"rule":"records_curated","failed_records":len(valid),"status":"INFO"},
    ]
    valid["transaction_date"] = valid["transaction_date"].dt.strftime("%Y-%m-%d")
    return valid.reset_index(drop=True), pd.DataFrame(report_rows)
