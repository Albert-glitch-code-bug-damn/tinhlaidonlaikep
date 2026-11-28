# Fintech Principles

Course repository for Fintech Principles. It holds my coursework and small programs.

## Interest calculator

A web calculator that compares simple interest and compound interest.

| Type | Formula |
|---|---|
| Simple interest | A = C × (1 + i × n) |
| Compound interest | B = C × (1 + i)^n |

- C: deposit (principal)
- i: interest rate per period (typed as a percentage, so 1 means 1%)
- n: number of periods

The rate and the term must use the same unit, for example % per month and months.

**Live app:** (paste the Streamlit link here after deploying)

### Files

- `app.py`: the Streamlit web app
- `interest.py`: the two formulas
- `calculator_terminal.py`: the same calculator for the terminal or Google Colab
- `requirements.txt`: packages Streamlit needs

### Run it on your computer

You need Python 3.

```
pip install -r requirements.txt
streamlit run app.py
```

For the terminal version: `python calculator_terminal.py`

### Example

Deposit 100,000,000 VND, 1% per month, 3 months:

- Simple interest: 103,000,000 VND
- Compound interest: 103,030,100 VND (30,100 VND more)
