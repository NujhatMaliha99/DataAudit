from dataaudit.utils.formatting import print_section
from dataaudit.utils.table import print_table


def print_console_report(filepath, report):
    print_section("DataAudit Pro Report")
    print(f"Dataset: {filepath}")
    print(f"Rows: {report['shape']['rows']}")
    print(f"Columns: {report['shape']['columns']}")
    print(f"Quality Score: {report['quality_score']['score']}/100")
    print(f"Quality Grade: {report['quality_score']['grade']}")

    print_section("Column Types")
    print(f"Numeric: {', '.join(report['types']['numeric']) or 'None'}")
    print(f"Categorical: {', '.join(report['types']['categorical']) or 'None'}")

    print_section("Missing Values")
    rows = [[i["column"], i["missing_count"], f"{i['missing_percent']}%"] for i in report["missing"]["columns"] if i["missing_count"] > 0]
    print_table(["Column", "Missing", "Percent"], rows)

    print_section("Duplicates")
    print(f"Duplicate rows: {report['duplicates']['duplicate_rows']}")
    print(f"Duplicate percent: {report['duplicates']['duplicate_percent']}%")

    print_section("Class Imbalance")
    imbalance = report["imbalance"]
    if imbalance["enabled"]:
        rows = [[i["class"], i["count"], f"{i['percent']}%"] for i in imbalance["distribution"]]
        print_table(["Class", "Count", "Percent"], rows)
        print(f"Severity: {imbalance['severity']}")
    else:
        print(imbalance["message"])

    print_section("Outliers")
    rows = [[c, d["outlier_count"], f"{d['outlier_percent']}%"] for c, d in report["outliers"].items() if d["outlier_count"] > 0]
    print_table(["Column", "Outliers", "Percent"], rows)

    print_section("Suggestions")
    for suggestion in report["suggestions"]:
        print(f"- {suggestion}")
