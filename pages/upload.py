"""Expense Tracker – Upload Page
=================================

Provides a clean Streamlit UI for uploading expense data. Users can upload a
CSV file (full expense report) or a PDF bank statement. The file is routed to
the appropriate handler in ``utils.csv_handler`` or ``utils.pdf_handler`` and a
preview of the resulting :class:`pandas.DataFrame` is displayed.

The implementation is intentionally simple and beginner‑friendly while still
being professional:

* Single ``st.file_uploader`` accepting ``.csv`` and ``.pdf`` files.
* Automatic routing based on file extension.
* Friendly error handling – any exception raised by the handlers is caught and
  shown with ``st.error``.
* Data preview limited to the first 500 rows to keep the UI responsive.

Only this file is modified as requested; the rest of the application remains
unchanged.
"""

from __future__ import annotations

import streamlit as st
import pandas as pd

# Helper functions that perform the heavy‑lifting for each file type.
from utils.csv_handler import process_uploaded_csv
from utils.pdf_handler import process_uploaded_pdf

__all__ = ["main", "run"]

# Provide a ``run`` entry point expected by ``app.py``. It simply forwards to ``main``.
def run() -> None:
    """Compatibility wrapper for Streamlit navigation.

    ``app.py`` imports the module and calls ``upload.run()``. Historically the
    function was named ``main``; exposing ``run`` maintains the public API
    without altering existing logic.
    """
    main()


def _process_file(uploaded_file: st.runtime.uploaded_file_manager.UploadedFile) -> pd.DataFrame:
    """Route the uploaded file to the correct processing function.

    Parameters
    ----------
    uploaded_file:
        The file object returned by ``st.file_uploader``.

    Returns
    -------
    pandas.DataFrame
        Cleaned data ready for further analysis.
    """
    filename = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()

    if filename.endswith('.csv'):
        return process_uploaded_csv(file_bytes)
    if filename.endswith('.pdf'):
        return process_uploaded_pdf(file_bytes)
    raise ValueError("Unsupported file type. Please upload a CSV or PDF file.")


def main() -> None:
    """Render the upload page in Streamlit.

    The function is small so it can be imported and called from ``app.py`` or
    any other Streamlit entry point without side effects.
    """
    st.title("📤 Upload Expenses")
    st.write(
        "Upload a CSV file exported from the expense tracker or a PDF bank "
        "statement. The data will be parsed and a preview displayed below."
    )

    uploaded_file = st.file_uploader(
        "Choose a CSV or PDF file",
        type=["csv", "pdf"],
        accept_multiple_files=False,
    )

    if uploaded_file is not None:
        try:
            df = _process_file(uploaded_file)
            # Store the processed DataFrame in session state for other pages
            st.session_state["expenses"] = df
            st.success("File processed successfully!")
            preview_rows = min(len(df), 500)
            st.subheader("Data preview")
            st.dataframe(df.head(preview_rows))
        except Exception as exc:  # pragma: no cover – UI error handling
            st.error(f"Error processing file: {exc}")
    else:
        # Show a helpful placeholder when no file has been uploaded yet.
        st.info(
            "No file uploaded. Please use the uploader above to select a CSV or PDF file. "
            "A preview of the first 500 rows will appear here once a file is processed."
        )
