# ==============================
# utils/csv_handler.py
# ==============================

from __future__ import annotations

import io
import pandas as pd

REQUIRED_COLUMNS = ["date", "description", "amount"]

COLUMN_MAPPING = {
    "date": ["date", "transaction date", "txn date", "value date"],
    "description": ["description", "narration", "remarks", "details", "particulars"],
    "amount": ["amount", "debit", "credit", "withdrawal", "deposit", "value"],
}


def _read_csv(file_bytes: bytes) -> pd.DataFrame:
    csv_str = file_bytes.decode("utf-8", errors="replace")
    return pd.read_csv(io.StringIO(csv_str))



def _normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    rename_map = {}

    for col in df.columns:
        clean_col = str(col).strip().lower()

        for target, variations in COLUMN_MAPPING.items():
            if clean_col in variations:
                rename_map[col] = target
                break

    df = df.rename(columns=rename_map)
    return df



def _validate_columns(df: pd.DataFrame):
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing:
        raise ValueError(
            f"Missing required column(s): {', '.join(missing)}. "
            f"Expected at least: date, description, amount"
        )



def _clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df["description"] = df["description"].astype(str).str.strip()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    df["amount"] = (
        df["amount"]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.replace(r"[^0-9.-]", "", regex=True)
    )
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    df = df.dropna(subset=["date", "description", "amount"], how="all")
    df = df.reset_index(drop=True)

    return df



def _add_category(df: pd.DataFrame) -> pd.DataFrame:
    from utils.categorizer import categorize

    df["category"] = df["description"].apply(
        lambda x: categorize(str(x)) if pd.notna(x) and str(x).strip() else "Other"
    )

    return df



def process_uploaded_csv(file_bytes: bytes) -> pd.DataFrame:
    df = _read_csv(file_bytes)

    if df.empty:
        raise ValueError("Uploaded CSV file is empty")

    df = _normalize_columns(df)
    _validate_columns(df)

    df = _clean_data(df)
    df = _add_category(df)

    final_columns = ["date", "description", "category", "amount"]
    df = df.reindex(columns=final_columns)

    return df
