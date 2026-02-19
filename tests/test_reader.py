import os
import pandas as pd
import pytest # pyright: ignore[reportMissingImports]
import pyreadstat
from pathlib import Path

from sasetl.reader import read_sas


@pytest.fixture
def sample_sas_file(tmp_path):
    """
    Create a temporary SAS file for testing.
    """
    df = pd.DataFrame({
        "id": [1, 2, 3],
        "name": ["Alice", "Bob", "Charlie"]
    })

    file_path = tmp_path / "test.sas7bdat"
    pyreadstat.write_sas7bdat(df, file_path)

    return file_path


def test_read_sas_success(sample_sas_file):
    """
    Test successful reading of a SAS file.
    """
    df = read_sas(sample_sas_file)

    assert isinstance(df, pd.DataFrame)
    assert not df.empty
    assert list(df.columns) == ["id", "name"]


def test_read_sas_file_not_found():
    """
    Test that FileNotFoundError is raised.
    """
    with pytest.raises(FileNotFoundError):
        read_sas("non_existent_file.sas7bdat")


def test_read_sas_invalid_extension(tmp_path):
    """
    Test that invalid file extension raises ValueError.
    """
    fake_file = tmp_path / "invalid.txt"
    fake_file.write_text("not a sas file")

    with pytest.raises(ValueError):
        read_sas(fake_file)
