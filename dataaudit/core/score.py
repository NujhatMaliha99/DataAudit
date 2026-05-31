def calculate_quality_score(report):
    score = 100
    score -= min(30, report["missing"]["missing_percent_total"] * 1.5)
    score -= min(20, report["duplicates"]["duplicate_percent"] * 2)
    outlier_cols = sum(1 for value in report["outliers"].values() if value["outlier_percent"] > 5)
    score -= min(20, outlier_cols * 5)
    score -= min(10, len(report["correlation"]["high_correlations"]) * 2)

    imbalance = report.get("imbalance", {})
    if imbalance.get("enabled") and imbalance.get("severity") == "high":
        score -= 15
    elif imbalance.get("enabled") and imbalance.get("severity") == "medium":
        score -= 8

    score = max(0, round(score, 2))
    grade = "Excellent" if score >= 85 else "Good" if score >= 70 else "Fair" if score >= 50 else "Poor"
    return {"score": score, "grade": grade}
