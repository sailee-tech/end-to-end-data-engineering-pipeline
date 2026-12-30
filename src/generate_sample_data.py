from pathlib import Path
import pandas as pd

def generate_sample_data(output_path="data/raw/transactions.csv"):
    rows = [
        ["TXN1001","2026-01-03","CUST001","CARD",125.50,"AED"],
        ["TXN1002","2026-01-03","CUST002","TRANSFER",950.00,"AED"],
        ["TXN1003","2026-01-04","CUST003","CASH",75.25,"AED"],
        ["TXN1004","2026-01-05","CUST004","CARD",310.00,"AED"],
        ["TXN1005","not-a-date","CUST005","TRANSFER",200.00,"AED"],
        ["TXN1006","2026-01-06","CUST006","CARD",-20.00,"AED"],
        ["TXN1006","2026-01-06","CUST006","CARD",20.00,"AED"],
        ["","2026-01-07","CUST007","CASH",40.00,"AED"],
        ["TXN1008","2026-01-07","CUST008"," ",40.00,"AED"],
        ["TXN1009","2026-01-08","CUST009","CARD",500.00,"USD"],
    ]
    columns = ["transaction_id","transaction_date","customer_id","transaction_type","amount","currency"]
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows, columns=columns).to_csv(path, index=False)
    return len(rows)

if __name__ == "__main__":
    print(f"Generated {generate_sample_data()} synthetic rows.")
