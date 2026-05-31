def duplicate_report(df):
    duplicate_rows = int(df.duplicated().sum())
    return {
        "duplicate_rows": duplicate_rows,
        "duplicate_percent": round((duplicate_rows / len(df)) * 100, 2) if len(df) else 0
    }
