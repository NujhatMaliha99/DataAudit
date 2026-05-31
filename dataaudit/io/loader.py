from pathlib import Path
import pandas as pd
from dataaudit.utils.errors import FileLoadError


def load_csv(filepath):
    path = Path(filepath)
    if not path.exists():
        raise FileLoadError(f"File not found: {filepath}")
    if path.suffix.lower() != ".csv":
        raise FileLoadError("Only CSV files are supported.")
    try:
        return pd.read_csv(path)
    except Exception as error:
        raise FileLoadError(f"Could not load CSV: {error}")
