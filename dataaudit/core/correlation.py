def correlation_report(df, threshold=0.85):
    numeric_df = df.select_dtypes(include=["number"])
    if numeric_df.shape[1] < 2:
        return {"enabled": False, "high_correlations": []}
    corr = numeric_df.corr(numeric_only=True)
    high = []
    cols = corr.columns.tolist()
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            value = corr.loc[cols[i], cols[j]]
            if abs(value) >= threshold:
                high.append({"column_a": cols[i], "column_b": cols[j], "correlation": round(float(value), 4)})
    return {"enabled": True, "high_correlations": high}
