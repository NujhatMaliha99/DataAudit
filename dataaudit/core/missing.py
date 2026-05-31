def missing_value_report(df):
    total_cells = df.shape[0] * df.shape[1]
    total_missing = int(df.isna().sum().sum())
    columns = []
    for column in df.columns:
        missing_count = int(df[column].isna().sum())
        columns.append({
            "column": column,
            "missing_count": missing_count,
            "missing_percent": round((missing_count / len(df)) * 100, 2) if len(df) else 0
        })
    return {
        "total_missing": total_missing,
        "missing_percent_total": round((total_missing / total_cells) * 100, 2) if total_cells else 0,
        "columns": columns
    }
