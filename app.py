"""Main entry point for the Expense Tracker Streamlit application.

Provides a simple sidebar navigation that loads the three core pages of
the project:

* ``pages/upload.py`` – Upload CSV/PDF files.
* ``pages/dashboard.py`` – Visual overview of expenses.
* ``pages/reports.py`` – Detailed expense reports.

Each page module must expose a ``run()`` function containing its Streamlit
logic.  This file keeps the structure beginner‑friendly and avoids any
unnecessary complexity.
"""

import streamlit as st

# Import page modules – they are expected to define a ``run`` function.
from pages import upload, dashboard, reports


def main() -> None:
    """Render the Streamlit app with a sidebar for navigation."""
    st.set_page_config(
        page_title="Expense Tracker",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Go to",
        ("Upload", "Dashboard", "Reports"),
        index=0,
    )

    if page == "Upload":
        upload.run()
    elif page == "Dashboard":
        dashboard.run()
    elif page == "Reports":
        reports.run()


if __name__ == "__main__":
    # Allows ``python app.py`` to launch the Streamlit UI directly.
    main()
