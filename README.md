# End-to-End Data Engineering Pipeline

A reproducible batch ETL pipeline using Python, Pandas and SQLite. It ingests synthetic transaction data, validates and transforms records, produces curated outputs and a data-quality report, and loads valid records into a local analytical database.

> **Privacy:** all sample records are synthetic. No employer, bank or client data is included.

## Business problem
A data team receives transaction extracts with inconsistent values, invalid dates, missing identifiers and duplicates. This project demonstrates how to turn those files into validated, analytics-ready data with an auditable quality summary.

## Architecture

```text
CSV input -> Extract + schema validation -> Transform + data quality checks
                                                |             |
                                                v             v
                                         Curated CSV    Quality report
                                                |
                                                v
                                          SQLite store
                                                |
                                                v
                                           SQL analysis
```

## Why these technologies and design choices?

- **Python:** a common language for data integration and automation. It keeps ingestion, transformation and loading in one readable codebase.
- **Pandas:** appropriate for the deliberately small, local sample dataset. It offers straightforward date parsing, type conversion, cleaning and validation. For large distributed workloads, the transformation layer can be ported to PySpark.
- **SQLite:** chosen because it is serverless, file-based and requires no credentials or database installation. Recruiters can clone and run the project locally. For concurrent production workloads or larger enterprise data, PostgreSQL or a cloud warehouse would be a better fit.
- **Batch ETL:** a clear starting architecture for periodic CSV extracts. Extract, transform and load are separate modules, so each stage can be replaced or scheduled independently.
- **CSV outputs:** easy to inspect and share. A future iteration can add Parquet for compressed, columnar storage.
- **Pytest:** provides repeatable checks for the data transformation and input schema, helping prevent regressions.
- **JSON configuration:** separates file paths from code and makes local setup easier to adjust.

## Features
- CSV ingestion and schema validation
- Text standardization and date/amount parsing
- Required-field and positive-amount checks
- Duplicate transaction ID removal
- Rule-level quality report
- Curated CSV output and SQLite loading
- Logging and configurable paths
- Automated tests

## Project structure

```text
├── config/config.json
├── data/raw/
├── data/processed/
├── docs/demo.gif
├── reports/
├── sql/analytics_queries.sql
├── src/
│   ├── extract.py
│   ├── generate_sample_data.py
│   ├── load.py
│   ├── pipeline.py
│   └── transform.py
├── tests/
│   ├── test_extract.py
│   └── test_transform.py
├── requirements.txt
└── README.md
```

## Setup

**Prerequisites:** Python 3.10+ and pip.

Create a virtual environment:

Windows PowerShell:
```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install packages:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Generate synthetic input:
```bash
python -m src.generate_sample_data
```

Run the ETL:
```bash
python -m src.pipeline
```

Run tests:
```bash
pytest -v
```

## Expected outputs

- `data/processed/transactions_curated.csv` — valid, standardized, unique records
- `reports/quality_report.csv` — rule-level failed record counts and statuses
- `warehouse.db` — SQLite database with a `transactions` table

The generated sample contains 10 rows and should produce 6 curated records. This is an expected result for the included synthetic sample, not a production performance claim.

## Example SQL

```sql
SELECT transaction_type, COUNT(*) AS transaction_count,
       ROUND(SUM(amount), 2) AS total_amount
FROM transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;
```

More queries are in `sql/analytics_queries.sql`.

## Demo

![Pipeline demo](docs/demo.gif)

The animation shows the sample-data generation, pipeline execution, test run and output files.

## Testing coverage
- Missing input file
- Missing required schema columns
- Invalid dates and non-positive amounts
- Duplicate transaction removal
- Text normalization

## Limitations and next steps
This is a local portfolio implementation, not a production banking platform. Possible extensions:
1. Add PySpark for distributed transformations.
2. Add incremental loads, idempotency and batch audit metadata.
3. Add PostgreSQL or a cloud data warehouse destination.
4. Add orchestration, monitoring and CI.
5. Add Parquet output and date partitioning.

## Author
**[Your Name]** | Data & Python Engineer | Data Engineering | Analytics | AI  
GitHub: `https://github.com/[your-github-username]`
