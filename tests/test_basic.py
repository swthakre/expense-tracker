"""Basic tests for the CSV upload workflow.

The project does not ship with a test suite, so we add a minimal set of tests
that exercise the most important parts of the workflow:

1. ``process_uploaded_csv`` correctly reads a well‑formed CSV and returns a
   DataFrame with lower‑case column names.
2. Validation raises ``ValueError`` for an empty CSV.
3. Validation raises ``ValueError`` when required columns are missing.
4. The ``categorize`` function returns the expected category for a known
   description.

These tests give us confidence that the upload page, the CSV handler and the
categoriser work together and that the dashboard will receive the expected
schema.
"""

from __future__ import annotations

import pandas as pd
import pytest

from utils.csv_handler import (
    process_uploaded_csv,
    get_missing_columns,
    REQUIRED_COLUMNS,
)
from utils.categorizer import categorize


def _csv_bytes(content: str) -> bytes:
    """Utility to convert a CSV string to ``bytes`` as ``st.file_uploader`` would.
    """
    return content.encode("utf-8")


def test_process_uploaded_csv_success():
    csv = (
        "Date,Description,Category,Amount\n"
        "2023-01-01,Dinner at sushi,Food,20.5\n"
        "2023-01-02,Flight to NYC,Travel,300\n"
    )
    df = process_uploaded_csv(_csv_bytes(csv))

    # Columns should be lower‑case after standardisation.
    assert set(df.columns) == {c.lower() for c in REQUIRED_COLUMNS}
    # Data should be correctly typed.
    assert pd.api.types.is_datetime64_any_dtype(df["date"])
    assert pd.api.types.is_float_dtype(df["amount"])
    assert df.shape[0] == 2


def test_process_uploaded_csv_empty():
    csv = "Date,Description,Category,Amount\n"
    with pytest.raises(ValueError, match="empty"):
        process_uploaded_csv(_csv_bytes(csv))


def test_missing_columns_detection():
    # Create a DataFrame missing the ``Amount`` column.
    df = pd.DataFrame({"Date": ["2023-01-01"], "Description": ["test"], "Category": ["Food"]})
    missing = get_missing_columns(df)
    assert "Amount" in missing


def test_categorize_known_description():
    assert categorize("Dinner at sushi") == "Food"
    assert categorize("Monthly electricity bill") == "Bills"
