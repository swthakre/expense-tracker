# ==============================
# utils/pdf_handler.py
# ==============================

from __future__ import annotations

import io
import re
import pandas as pd
import pdfplumber



def _extract_text(pdf_bytes: bytes) -> list:
    rows = []

    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            lines = text.split("\n")
            rows.extend(lines)

    return rows



def _parse_transactions(lines: list) -> pd.DataFrame:
    data = []

    date_pattern = r"\d{2}[/-]\d{2}[/-]\d{4}"
    amount_pattern = r"-?[\d,]+\.\d{2}"

    for line in lines:
        line = str(line).strip()

        if not line:
            continue

        date_match = re.search(date_pattern, line)
        amount_match = re.search(amount_pattern, line)

        if not date_match or not amount_match:
            continue

        date = date_match.group()
        amount = amount_match.group()

        description = line
        description = description.replace(date, "")
        description = description.replace(amount, "")
        description = description.strip(" -")

        if not description:
            continue

        data.append({
            "date": date,
            "description": description,
            "amount": amount,
        })

    return pd.DataFrame(data)



def _clean_data(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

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



def process_uploaded_pdf(file_bytes: bytes) -> pd.DataFrame:
    lines = _extract_text(file_bytes)

    if not lines:
        raise ValueError("No readable content found in PDF")

    df = _parse_transactions(lines)

    if df.empty:
        raise ValueError("No valid transactions found in PDF")

    df = _clean_data(df)
    df = _add_category(df)

    final_columns = ["date", "description", "category", "amount"]
    df = df.reindex(columns=final_columns)

    return df
