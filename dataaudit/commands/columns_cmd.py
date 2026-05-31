from dataaudit.io.loader import load_csv


def run_columns(filepath):
    df = load_csv(filepath)
    print("Columns:")
    for column in df.columns:
        print(f"- {column}")
