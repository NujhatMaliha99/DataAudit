from dataaudit.io.loader import load_csv


def run_preview(filepath, rows=5):
    df = load_csv(filepath)
    print(df.head(rows).to_string(index=False))
