def outlier_report(df):
    results = {}
    for column in df.select_dtypes(include=["number"]).columns:
        s = df[column].dropna()
        if s.empty:
            continue
        q1 = s.quantile(0.25)
        q3 = s.quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        outliers = s[(s < lower) | (s > upper)]
        results[column] = {
            "outlier_count": int(outliers.count()),
            "outlier_percent": round((outliers.count() / len(s)) * 100, 2),
            "lower_bound": round(lower, 4),
            "upper_bound": round(upper, 4),
        }
    return results
