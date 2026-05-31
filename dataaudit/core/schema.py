def dataset_shape(df):
    return {"rows": int(df.shape[0]), "columns": int(df.shape[1])}


def detect_column_types(df):
    return {
        "numeric": df.select_dtypes(include=["number"]).columns.tolist(),
        "categorical": df.select_dtypes(include=["object", "category", "bool"]).columns.tolist(),
        "datetime": df.select_dtypes(include=["datetime"]).columns.tolist(),
    }
