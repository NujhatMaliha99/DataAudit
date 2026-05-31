from pathlib import Path
import csv

EXPORT_DIR = Path("exports")
EXPORT_DIR.mkdir(exist_ok=True)


def export_key_value_csv(report, filename="dataaudit_report.csv"):
    path = EXPORT_DIR / filename
    rows = [
        ["Metric", "Value"],
        ["Rows", report["shape"]["rows"]],
        ["Columns", report["shape"]["columns"]],
        ["Missing Values", report["missing"]["total_missing"]],
        ["Duplicate Rows", report["duplicates"]["duplicate_rows"]],
        ["Quality Score", report["quality_score"]["score"]],
        ["Quality Grade", report["quality_score"]["grade"]],
    ]
    with open(path, "w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(rows)
    return path
