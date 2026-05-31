from dataaudit.core.schema import dataset_shape, detect_column_types
from dataaudit.core.missing import missing_value_report
from dataaudit.core.duplicates import duplicate_report
from dataaudit.core.statistics import numeric_statistics, categorical_statistics
from dataaudit.core.imbalance import class_imbalance_report
from dataaudit.core.outliers import outlier_report
from dataaudit.core.correlation import correlation_report
from dataaudit.core.score import calculate_quality_score
from dataaudit.core.suggestions import generate_suggestions


def analyze_dataframe(df, target=None):
    report = {
        "shape": dataset_shape(df),
        "columns": list(df.columns),
        "types": detect_column_types(df),
        "missing": missing_value_report(df),
        "duplicates": duplicate_report(df),
        "numeric_statistics": numeric_statistics(df),
        "categorical_statistics": categorical_statistics(df),
        "imbalance": class_imbalance_report(df, target),
        "outliers": outlier_report(df),
        "correlation": correlation_report(df),
    }
    report["quality_score"] = calculate_quality_score(report)
    report["suggestions"] = generate_suggestions(report)
    return report
