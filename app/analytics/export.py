import os
import csv
from typing import Iterable
from app.analytics.schema import AnalyticsRecord


EXPORT_DIR = "data/exports"
CSV_PATH = os.path.join(EXPORT_DIR, "analytics_records_structured.csv")


def append_analytics_to_csv(records: Iterable[AnalyticsRecord]):
    os.makedirs(EXPORT_DIR, exist_ok=True)
    records = list(records)
    if not records:
        return

    fieldnames = records[0].model_dump().keys()
    file_exists = os.path.exists(CSV_PATH)

    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=";")
        if not file_exists:
            writer.writeheader()
        for r in records:
            writer.writerow(r.model_dump())
