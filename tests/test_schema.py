import pandas as pd
from dataaudit.core.schema import detect_column_types

def test_detect_column_types():
    df = pd.DataFrame({"age": [1, 2], "name": ["A", "B"]})
    result = detect_column_types(df)
    assert "age" in result["numeric"]
    assert "name" in result["categorical"]
