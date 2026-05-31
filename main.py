from dataaudit.cli import build_parser
from dataaudit.commands.analyze_cmd import run_analyze
from dataaudit.commands.preview_cmd import run_preview
from dataaudit.commands.columns_cmd import run_columns
from dataaudit.utils.errors import DataAuditError


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "analyze":
            run_analyze(args.filepath, args.target, args.html, args.csv)
        elif args.command == "preview":
            run_preview(args.filepath, args.rows)
        elif args.command == "columns":
            run_columns(args.filepath)
        else:
            parser.print_help()
    except DataAuditError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
