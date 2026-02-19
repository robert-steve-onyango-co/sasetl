import pandas as pd # pyright: ignore[reportMissingModuleSource]

def check_nulls(df: pd.DataFrame) -> pd.Series:
    return df.isnull().sum()

def validate_columns(df: pd.DataFrame, required_cols: list):
    missing = set(required_cols) - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    return True

def check_unique(df: pd.DataFrame, column: str):
    if df[column].duplicated().any():
        raise ValueError(f"Duplicates found in {column}")
    return True
