import json
import logging
from pathlib import Path
from src.extract import extract_transactions
from src.transform import transform_transactions
from src.load import load_to_sqlite

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger(__name__)

def run_pipeline(config_path="config/config.json"):
    with open(config_path, encoding="utf-8") as stream:
        config = json.load(stream)
    logger.info("Pipeline started")
    raw = extract_transactions(config["input_path"])
    curated, quality = transform_transactions(raw)
    curated_path, report_path = Path(config["curated_path"]), Path(config["quality_report_path"])
    curated_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    curated.to_csv(curated_path, index=False)
    quality.to_csv(report_path, index=False)
    load_to_sqlite(curated, config["database_path"])
    logger.info("Received %s rows; curated %s rows", len(raw), len(curated))
    logger.info("Quality report: %s", report_path)
    logger.info("SQLite warehouse: %s", config["database_path"])
    logger.info("Pipeline completed")
    return len(raw), len(curated)
