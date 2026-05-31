def generate_suggestions(report):
    suggestions = []
    if report["missing"]["total_missing"] > 0:
        suggestions.append("Handle missing values using imputation, removal, or domain-specific replacement.")
    if report["duplicates"]["duplicate_rows"] > 0:
        suggestions.append("Remove or review duplicate rows before model training.")
    for column, data in report["outliers"].items():
        if data["outlier_percent"] > 5:
            suggestions.append(f"Review outliers in numeric column '{column}'.")
    if report["correlation"]["high_correlations"]:
        suggestions.append("Review highly correlated features to reduce redundancy.")
    imbalance = report.get("imbalance", {})
    if imbalance.get("enabled") and imbalance.get("severity") in ["medium", "high"]:
        suggestions.append("Consider oversampling, undersampling, or class weights.")
    if not suggestions:
        suggestions.append("Dataset looks clean for initial ML experimentation.")
    return suggestions
