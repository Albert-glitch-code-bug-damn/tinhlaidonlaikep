"""Interest calculators (Streamlit web app).

Tab 1: simple vs compound interest (A = C(1 + i n), B = C(1 + i)^n).
Tab 2: term deposit with dates, fixed-term and non-term rates, and payment options.

Run locally:  streamlit run app.py
"""

from datetime import date

import pandas as pd
import streamlit as st

from interest import compound_interest, deposit_result, simple_interest

st.set_page_config(page_title="Interest Calculator", page_icon="💰")
st.title("Interest Calculator")

tab_basic, tab_deposit = st.tabs(["Simple vs compound", "Term deposit"])


def money(value, currency):
    """Format a number as money: 2 decimals for USD, none for VND."""
    return f"{value:,.2f} {currency}" if currency == "USD" else f"{value:,.0f} {currency}"


# ---------------------------------------------------------------- tab 1
with tab_basic:
    st.write("Compare simple interest and compound interest on a deposit.")
    st.latex(r"A = C \times (1 + i \times n)\quad\text{(simple)}")
    st.latex(r"B = C \times (1 + i)^n\quad\text{(compound)}")

    unit = st.selectbox("Period unit", ["month", "year"])
    c = st.number_input(
        "Deposit C (VND)", min_value=0.0, value=100_000_000.0, step=1_000_000.0, format="%.0f"
    )
    rate = st.number_input(
        f"Interest rate i (% per {unit})", min_value=0.0, value=1.0, step=0.1, format="%.4f"
    )
    n = st.number_input(f"Term n (number of {unit}s)", min_value=1, value=3, step=1)

    if st.button("Calculate", type="primary", key="calc_basic"):
        i = rate / 100
        a = simple_interest(c, i, n)
        b = compound_interest(c, i, n)

        col1, col2 = st.columns(2)
        col1.metric("Simple interest, A", f"{a:,.0f} VND", f"+{a - c:,.0f} interest")
        col2.metric("Compound interest, B", f"{b:,.0f} VND", f"+{b - c:,.0f} interest")
        st.write(f"Compound interest earns **{b - a:,.0f} VND** more than simple interest.")

        periods = list(range(0, int(n) + 1))
        chart_data = pd.DataFrame(
            {
                "Simple": [simple_interest(c, i, k) for k in periods],
                "Compound": [compound_interest(c, i, k) for k in periods],
            },
            index=pd.Index(periods, name=f"{unit}s"),
        )
        st.line_chart(chart_data)
        st.dataframe(chart_data.style.format("{:,.0f}"))

# ---------------------------------------------------------------- tab 2
with tab_deposit:
    st.write("Interest on a term deposit. Rates are per year.")

    currency = st.selectbox("Currency", ["USD", "VND"])
    amount = st.number_input("Amount of money", min_value=0.0, value=5000.0, step=100.0)
    term = st.number_input("Term (months)", min_value=1, value=3, step=1)
    d_in = st.date_input("Date of deposit", value=date(2026, 11, 28), format="DD/MM/YYYY")
    d_out = st.date_input("Date of withdrawal", value=date(2027, 2, 28), format="DD/MM/YYYY")
    fixed = st.number_input(
        "Fixed-term interest rate (% per year)", min_value=0.0, value=5.0, step=0.1, format="%.2f"
    )
    non_term = st.number_input(
        "Non-term interest rate (% per year)", min_value=0.0, value=0.5, step=0.1, format="%.2f"
    )
    method_label = st.radio("Interest type", ["Simple interest", "Compound interest"])
    payout_label = st.radio(
        "When is interest received?",
        ["Receive monthly interest", "Receive interest at the end of term",
         "Receive interest at the beginning of term"],
    )

    if st.button("Calculate", type="primary", key="calc_deposit"):
        method = "simple" if method_label.startswith("Simple") else "compound"
        payout = {"Receive monthly interest": "monthly",
                  "Receive interest at the end of term": "end",
                  "Receive interest at the beginning of term": "begin"}[payout_label]
        try:
            r = deposit_result(amount, int(term), d_in, d_out, fixed, non_term, method, payout)
        except ValueError as error:
            st.error(str(error))
        else:
            col1, col2 = st.columns(2)
            col1.metric("Total interest", money(r["total_interest"], currency))
            col2.metric("Total received (with principal)", money(r["total_received"], currency))
            st.write(
                f"Maturity date: **{r['maturity']:%d/%m/%Y}**. "
                f"Days held: **{r['days_held']}**. "
                f"Rate used: **{r['rate_used']}% per year**."
            )
            for note in r["notes"]:
                st.info(note)
            table = pd.DataFrame(
                {
                    "Date": [f"{d:%d/%m/%Y}" for d, _ in r["payments"]],
                    "Interest paid": [money(v, currency) for _, v in r["payments"]],
                }
            )
            st.table(table)
