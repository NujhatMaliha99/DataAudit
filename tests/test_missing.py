import pandas as pd
from dataaudit.core.missing import missing_value_report

def test_missing_value_report():
    df = pd.DataFrame({"a": [1, None, 3], "b": [1, 2, 3]})
    assert missing_value_report(df)["total_missing"] == 1
