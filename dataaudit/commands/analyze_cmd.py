from dataaudit.io.loader import load_csv
from dataaudit.io.exporter import export_key_value_csv
from dataaudit.core.analyzer import analyze_dataframe
from dataaudit.reports.console_report import print_console_report
from dataaudit.reports.html_report import generate_html_report


def run_analyze(filepath, target=None, make_html=False, make_csv=False):
    df = load_csv(filepath)
    report = analyze_dataframe(df, target=target)
    print_console_report(filepath, report)
    if make_html:
        print(f"HTML report generated: {generate_html_report(filepath, report)}")
    if make_csv:
        print(f"CSV report generated: {export_key_value_csv(report)}")
