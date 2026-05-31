from dataaudit.utils.errors import ColumnNotFoundError


def class_imbalance_report(df, target):
    if target is None:
        return {"enabled": False, "message": "No target column provided."}
    if target not in df.columns:
        raise ColumnNotFoundError(f"Target column not found: {target}")
    counts = df[target].value_counts(dropna=False)
    total = len(df)
    distribution = [
        {"class": str(label), "count": int(count), "percent": round((count / total) * 100, 2)}
        for label, count in counts.items()
    ]
    if len(counts) <= 1 or counts.min() == 0:
        ratio, severity = None, "unknown"
    else:
        ratio = round(counts.max() / counts.min(), 3)
        severity = "low" if ratio < 1.5 else "medium" if ratio < 3 else "high"
    return {
        "enabled": True,
        "target": target,
        "distribution": distribution,
        "imbalance_ratio": ratio,
        "severity": severity
    }
