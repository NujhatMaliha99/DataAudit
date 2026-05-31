import pandas as pd
from dataaudit.core.duplicates import duplicate_report

def test_duplicate_report():
    df = pd.DataFrame({"a": [1, 1, 2], "b": [3, 3, 4]})
    assert duplicate_report(df)["duplicate_rows"] == 1
