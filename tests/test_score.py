from dataaudit.core.score import calculate_quality_score

def test_calculate_quality_score():
    report = {"missing": {"missing_percent_total": 0}, "duplicates": {"duplicate_percent": 0}, "outliers": {}, "correlation": {"high_correlations": []}, "imbalance": {"enabled": False}}
    assert calculate_quality_score(report)["score"] == 100
