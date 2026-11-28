"""Simple and compound interest calculator (Streamlit web app).

Run locally:  streamlit run app.py
"""

import pandas as pd
import streamlit as st

from interest import compound_interest, simple_interest

st.set_page_config(page_title="Interest Calculator", page_icon="💰")

st.title("Interest Calculator")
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

if st.button("Calculate", type="primary"):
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
