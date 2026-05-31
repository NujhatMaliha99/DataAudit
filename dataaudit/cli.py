import argparse


def build_parser():
    parser = argparse.ArgumentParser(
        prog="DataAudit Pro",
        description="Dataset Quality Analyzer for Machine Learning"
    )
    subparsers = parser.add_subparsers(dest="command")

    analyze = subparsers.add_parser("analyze", help="Analyze a CSV dataset")
    analyze.add_argument("filepath")
    analyze.add_argument("--target")
    analyze.add_argument("--html", action="store_true")
    analyze.add_argument("--csv", action="store_true")

    preview = subparsers.add_parser("preview", help="Preview dataset rows")
    preview.add_argument("filepath")
    preview.add_argument("--rows", type=int, default=5)

    columns = subparsers.add_parser("columns", help="List dataset columns")
    columns.add_argument("filepath")
    return parser
