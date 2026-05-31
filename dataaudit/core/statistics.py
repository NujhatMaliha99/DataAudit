def numeric_statistics(df):
    stats = {}
    for column in df.select_dtypes(include=["number"]).columns:
        s = df[column].dropna()
        stats[column] = {
            "mean": round(s.mean(), 4) if not s.empty else None,
            "median": round(s.median(), 4) if not s.empty else None,
            "std": round(s.std(), 4) if not s.empty else None,
            "min": round(s.min(), 4) if not s.empty else None,
            "max": round(s.max(), 4) if not s.empty else None,
        }
    return stats


def categorical_statistics(df, limit=10):
    stats = {}
    for column in df.select_dtypes(include=["object", "category", "bool"]).columns:
        counts = df[column].value_counts(dropna=False).head(limit)
        stats[column] = {str(k): int(v) for k, v in counts.items()}
    return stats
