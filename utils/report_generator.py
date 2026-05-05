"""utils.report_generator
=================================
Utility for exporting the processed expense ``pandas.DataFrame`` to an Excel
workbook.  The implementation is deliberately straightforward so that a
beginner can follow the logic without needing to understand the full ``openpyxl``
API.

The generated workbook contains three kinds of sheets:

* **All Transactions** – a copy of the original, cleaned data.
* **Category sheets** – one sheet per unique value in the ``Category`` column,
  containing only the rows that belong to that category.
* **Summary** – a small table that shows the total amount per category and the
  grand total.

All reports are saved under ``reports/generated_reports``.  The function
``generate_report`` returns the absolute path of the created file so callers can
display a link or open the file directly.

The module purposefully avoids any heavy‑weight abstractions; it uses only the
standard library, ``pandas`` (already a project dependency) and ``openpyxl``.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

import pandas as pd
from openpyxl import Workbook
from openpyxl.utils import get_column_letter

__all__ = ["generate_report"]


def _ensure_output_dir() -> Path:
    """Return the directory where reports are stored, creating it if needed.

    The project already contains ``reports/generated_reports``; this helper
    guarantees the path exists regardless of the current working directory.
    """
    out_dir = Path(__file__).resolve().parents[2] / "reports" / "generated_reports"
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def _write_dataframe_to_sheet(ws, df: pd.DataFrame) -> None:
    """Write a ``pandas.DataFrame`` to the given worksheet.

    The first row receives the column headers, followed by the data rows.  Column
    widths are auto‑adjusted for readability.
    """
    for col_idx, column_name in enumerate(df.columns, start=1):
        ws.cell(row=1, column=col_idx, value=column_name)
    for row_idx, row in enumerate(df.itertuples(index=False), start=2):
        for col_idx, value in enumerate(row, start=1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    for i, column in enumerate(df.columns, start=1):
        max_length = max(
            [len(str(column))] + [len(str(v)) for v in df[column].astype(str).values]
        )
        ws.column_dimensions[get_column_letter(i)].width = max_length + 2


def _create_summary_sheet(wb: Workbook, df: pd.DataFrame) -> None:
    """Add a ``Summary`` sheet with totals per category and a grand total.

    The function expects the original dataframe to contain a ``Category`` column
    and an ``Amount`` column (numeric).  If those columns are missing the sheet
    will contain a helpful note instead of raising an exception – this keeps the
    report generation robust for edge‑case inputs.
    """
    ws = wb.create_sheet(title="Summary")
    required = {"Category", "Amount"}
    if not required.issubset(df.columns):
        ws.cell(row=1, column=1, value="Summary could not be generated – missing required columns.")
        return
    summary = (
        df.groupby("Category", dropna=False)["Amount"].sum().reset_index().rename(columns={"Amount": "Total"})
    )
    total_all = summary["Total"].sum()
    ws.cell(row=1, column=1, value="Category")
    ws.cell(row=1, column=2, value="Total")
    for idx, (cat, total) in enumerate(zip(summary["Category"], summary["Total"]), start=2):
        ws.cell(row=idx, column=1, value=cat)
        ws.cell(row=idx, column=2, value=total)
    grand_row = len(summary) + 2
    ws.cell(row=grand_row, column=1, value="Grand Total")
    ws.cell(row=grand_row, column=2, value=total_all)
    for cell in ws[1]:
        cell.font = cell.font.copy(bold=True)


def generate_report(df: pd.DataFrame, output_path: Optional[os.PathLike] = None) -> str:
    """Generate an Excel report from the processed expense ``DataFrame``.

    Parameters
    ----------
    df:
        The cleaned ``pandas.DataFrame`` produced by ``utils.csv_handler``.
    output_path:
        Optional explicit path for the workbook.  When omitted the file is saved
        inside ``reports/generated_reports`` with a name based on the current
        timestamp (e.g. ``expense_report_2023-09-15_14-30-00.xlsx``).

    Returns
    -------
    str
        The absolute path to the created Excel file.
    """
    out_dir = _ensure_output_dir()
    if output_path is None:
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"expense_report_{timestamp}.xlsx"
        output_path = out_dir / filename
    else:
        output_path = Path(output_path)
        if output_path.is_dir():
            output_path = output_path / "expense_report.xlsx"
    wb = Workbook()
    ws_all = wb.active
    ws_all.title = "All Transactions"
    _write_dataframe_to_sheet(ws_all, df)
    if "Category" in df.columns:
        for category in df["Category"].dropna().unique():
            safe_title = str(category)[:31]
            ws = wb.create_sheet(title=safe_title)
            _write_dataframe_to_sheet(ws, df[df["Category"] == category])
    _create_summary_sheet(wb, df)
    wb.save(output_path)
    return str(output_path.resolve())
