"""Interest formulas shared by app.py (web) and calculator_terminal.py (terminal).

Simple interest:   A = C * (1 + i * n)
Compound interest: B = C * (1 + i) ** n

C = deposit (principal), i = interest rate per period as a decimal (0.01 = 1%),
n = number of periods. Rate and term must use the same unit (e.g. % per month, months).
"""


def simple_interest(c, i, n):
    """Final amount with simple interest."""
    return c * (1 + i * n)


def compound_interest(c, i, n):
    """Final amount with compound interest."""
    return c * (1 + i) ** n
