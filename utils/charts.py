"""utils.charts
=================

Utility functions for generating expense visualisations used throughout the
Expense Tracker Streamlit application.  Only *matplotlib* is required – this
keeps the dependency list small and ensures the charts render correctly inside
Streamlit via ``st.pyplot``.

Two public helpers are provided:

* ``category_expense_chart`` – a bar chart that shows total spend per
  category.
* ``monthly_trend_chart`` – a line chart that displays the spending trend
  month‑by‑month.

Both functions accept a :class:`pandas.DataFrame` and return a Matplotlib
``Figure`` object, allowing the caller to embed the chart directly in a
Streamlit page.
"""

from __future__ import annotations

import pandas as pd
import matplotlib.pyplot as plt

__all__ = ["category_expense_chart", "monthly_trend_chart"]


def _validate_dataframe(df: pd.DataFrame, required: list[str]) -> None:
    """Ensure *df* contains the columns listed in *required*.

    Raises a ``ValueError`` with a clear message if any column is missing.
    """
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(
            f"DataFrame missing required column(s): {', '.join(missing)}"
        )


def category_expense_chart(
    df: pd.DataFrame,
    category_col: str = "category",
    amount_col: str = "amount",
) -> plt.Figure:
    """Return a bar chart of total expenses per category.

    The data is grouped by *category_col* and summed over *amount_col*.
    Bars are ordered from highest to lowest expense for a clean, professional
    look.
    """
    _validate_dataframe(df, [category_col, amount_col])

    agg = (
        df.groupby(category_col)[amount_col]
        .sum()
        .reset_index()
        .sort_values(by=amount_col, ascending=False)
    )

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(agg[category_col], agg[amount_col], color="#4e79a7")
    ax.bar_label(bars, fmt="%0.2f", padding=3)
    ax.set_xlabel("Category")
    ax.set_ylabel("Total Expense")
    ax.set_title("Expenses by Category")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    return fig


def _ensure_datetime(series: pd.Series) -> pd.Series:
    """Convert *series* to ``datetime64[ns]`` if necessary.

    Accepts strings, ``datetime`` objects or pandas timestamps.  Raises a
    ``ValueError`` with a helpful message on failure.
    """
    if not pd.api.types.is_datetime64_any_dtype(series):
        try:
            return pd.to_datetime(series)
        except Exception as exc:  # pragma: no cover – defensive
            raise ValueError(f"Unable to parse dates: {exc}") from exc
    return series


def monthly_trend_chart(
    df: pd.DataFrame,
    date_col: str = "date",
    amount_col: str = "amount",
) -> plt.Figure:
    """Return a line chart of total spend per month.

    The function groups expenses by the *year‑month* extracted from *date_col*.
    Missing months are filled with ``0`` to keep the timeline continuous.
    """
    _validate_dataframe(df, [date_col, amount_col])

    dates = _ensure_datetime(df[date_col])
    period = dates.dt.to_period("M")
    agg = (
        df.assign(_period=period)
        .groupby("_period")[amount_col]
        .sum()
        .reset_index()
    )

    if not agg.empty:
        start = agg["_period"].min().to_timestamp()
        end = agg["_period"].max().to_timestamp()
        all_months = pd.date_range(start=start, end=end, freq="MS")
        full = pd.DataFrame({"_period": all_months.to_period("M")})
        agg = full.merge(agg, on="_period", how="left").fillna({amount_col: 0})

    labels = agg["_period"].dt.strftime("%b %Y")
    values = agg[amount_col]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(labels, values, marker="o", color="#59a14f", linewidth=2)
    ax.set_xlabel("Month")
    ax.set_ylabel("Total Expense")
    ax.set_title("Monthly Spending Trend")
    ax.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.7)
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    fig.tight_layout()
    return fig
