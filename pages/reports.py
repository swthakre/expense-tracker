"""Expense Tracker – Reports Page
===================================

Provides a clean Streamlit UI for generating an Excel report from the uploaded
expense data. The page:

* Loads the processed ``DataFrame`` from ``st.session_state`` (key ``"expenses"``).
* Validates that the required columns are present.
* Offers a **Generate Excel Report** button.
* Calls :func:`utils.report_generator.generate_report` to create the workbook.
* Shows a success message and a download button for the generated file.

Only this file is modified – the rest of the application (upload page, dashboard,
etc.) remains unchanged.
"""

from __future__ import annotations

import os
import streamlit as st
import pandas as pd

# Report generator utility
from utils.report_generator import generate_report

__all__ = ["main", "run"]

def run() -> None:
    """Compatibility wrapper for ``app.py`` navigation.

    ``app.py`` expects each page module to expose a ``run`` function. The
    original implementation provided ``main``; this thin wrapper forwards the
    call, preserving existing behaviour.
    """
    main()


def _load_data() -> pd.DataFrame | None:
    """Retrieve the expenses DataFrame from ``st.session_state``.

    The upload page stores the processed DataFrame under the key ``"expenses"``.
    If the data is missing we return ``None`` so the caller can display a helpful
    message.
    """
    return st.session_state.get("expenses")


def _validate_data(df: pd.DataFrame) -> list[str]:
    """Check that the required columns exist.

    Returns a list of missing column names – empty if everything is fine.
    """
    required = {"amount", "category", "date"}
    return list(required - set(df.columns))


def main() -> None:
    """Render the reports page.

    The UI is intentionally minimal: a title, an optional info message when no
    data is available, a validation step, a button to trigger report creation,
    and a download button that appears after a successful generation.
    """
    st.title("📄 Generate Report")

    df = _load_data()
    if df is None or df.empty:
        st.info(
            "No expense data available. Please upload a CSV or PDF file on the "
            "'Upload' page first."
        )
        return

    missing = _validate_data(df)
    if missing:
        st.error(f"Data is missing required column(s): {', '.join(missing)}")
        return

    if st.button("Generate Excel Report"):
        try:
            report_path = generate_report(df)
            st.success("Report generated successfully!")
            with open(report_path, "rb") as f:
                st.download_button(
                    label="Download Report",
                    data=f,
                    file_name=os.path.basename(report_path),
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
        except Exception as exc:  # pragma: no cover – UI error handling
            st.error(f"Failed to generate report: {exc}")