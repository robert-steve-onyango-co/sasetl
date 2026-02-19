import pandas as pd # type: ignore
import pyreadstat # pyright: ignore[reportMissingImports]
from pathlib import Path

def read_sas(filepath: str) -> pd.DataFrame:
    """
    Reads a SAS file (.sas7bdat or .xpt) and returns a pandas DataFrame.
    """
    filepath = Path(filepath)

    if not filepath.exists():
        raise FileNotFoundError(f"{filepath} not found")

    df, meta = pyreadstat.read_sas7bdat(filepath) \
        if filepath.suffix == ".sas7bdat" \
        else pyreadstat.read_xport(filepath)

    return df
