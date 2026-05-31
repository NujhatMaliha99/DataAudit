from pathlib import Path
from html import escape


def generate_html_report(filepath, report):
    Path("exports").mkdir(exist_ok=True)
    output = Path("exports/dataaudit_report.html")

    missing_rows = "".join(
        f"<tr><td>{escape(i['column'])}</td><td>{i['missing_count']}</td><td>{i['missing_percent']}%</td></tr>"
        for i in report["missing"]["columns"]
    )
    outlier_rows = "".join(
        f"<tr><td>{escape(c)}</td><td>{d['outlier_count']}</td><td>{d['outlier_percent']}%</td></tr>"
        for c, d in report["outliers"].items()
    )
    suggestions = "".join(f"<li>{escape(s)}</li>" for s in report["suggestions"])

    imbalance = report["imbalance"]
    if imbalance["enabled"]:
        imbalance_html = "".join(
            f"<tr><td>{escape(i['class'])}</td><td>{i['count']}</td><td>{i['percent']}%</td></tr>"
            for i in imbalance["distribution"]
        )
    else:
        imbalance_html = f"<tr><td colspan='3'>{escape(imbalance['message'])}</td></tr>"

    html = f'''<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>DataAudit Pro Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; background: #f8fafc; color: #0f172a; margin: 40px; }}
    .card {{ background: white; border-radius: 18px; padding: 24px; margin-bottom: 20px; box-shadow: 0 8px 24px rgba(15,23,42,.08); }}
    .hero {{ background: linear-gradient(135deg, #1e3a8a, #2563eb, #7c3aed); color: white; }}
    table {{ width: 100%; border-collapse: collapse; }}
    th, td {{ padding: 10px; border-bottom: 1px solid #e2e8f0; text-align: left; }}
    th {{ background: #eff6ff; }}
    .score {{ font-size: 42px; font-weight: 800; }}
  </style>
</head>
<body>
  <div class="card hero">
    <h1>DataAudit Pro Report</h1>
    <p>Dataset: {escape(str(filepath))}</p>
    <div class="score">{report['quality_score']['score']}/100</div>
    <p>Grade: {escape(report['quality_score']['grade'])}</p>
  </div>
  <div class="card">
    <h2>Dataset Summary</h2>
    <p>Rows: {report['shape']['rows']}</p>
    <p>Columns: {report['shape']['columns']}</p>
    <p>Missing Values: {report['missing']['total_missing']}</p>
    <p>Duplicate Rows: {report['duplicates']['duplicate_rows']}</p>
  </div>
  <div class="card"><h2>Missing Values</h2><table><tr><th>Column</th><th>Missing</th><th>Percent</th></tr>{missing_rows}</table></div>
  <div class="card"><h2>Class Imbalance</h2><table><tr><th>Class</th><th>Count</th><th>Percent</th></tr>{imbalance_html}</table></div>
  <div class="card"><h2>Outliers</h2><table><tr><th>Column</th><th>Outliers</th><th>Percent</th></tr>{outlier_rows}</table></div>
  <div class="card"><h2>Suggestions</h2><ul>{suggestions}</ul></div>
</body>
</html>'''
    output.write_text(html, encoding="utf-8")
    return output
