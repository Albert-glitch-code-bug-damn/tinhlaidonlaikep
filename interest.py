"""Interest formulas shared by app.py (web) and calculator_terminal.py (terminal).

Simple interest:   A = C * (1 + i * n)
Compound interest: B = C * (1 + i) ** n

C = deposit (principal), i = interest rate per period as a decimal (0.01 = 1%),
n = number of periods. Rate and term must use the same unit (e.g. % per month, months).
"""

import calendar
from datetime import date


def simple_interest(c, i, n):
    """Final amount with simple interest."""
    return c * (1 + i * n)


def compound_interest(c, i, n):
    """Final amount with compound interest."""
    return c * (1 + i) ** n


def add_months(d, months):
    """Return date d moved forward by a number of months (day is clamped to month end)."""
    m = d.month - 1 + months
    year = d.year + m // 12
    month = m % 12 + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def deposit_result(amount, term_months, deposit_date, withdraw_date,
                   fixed_rate, non_term_rate, method, payout):
    """Interest on a term deposit.

    fixed_rate and non_term_rate are % per year.
    method: "simple" or "compound".
    payout: "monthly", "end" (end of term) or "begin" (beginning of term).

    Rules used:
    - Withdrawn on or after maturity: fixed rate for the term (i = rate / 12 per month).
      Any days after maturity earn the non-term rate (actual days / 365).
    - Withdrawn before maturity: the whole period earns the non-term rate
      (actual days / 365), simple interest, paid at withdrawal.
    - Compounding only happens when interest is paid at the end of the term.
      If interest is paid monthly or at the start, it is taken out, so the result is simple.
    Returns a dict with the payments, the total interest and notes.
    """
    if withdraw_date <= deposit_date:
        raise ValueError("The withdrawal date must be after the deposit date.")
    if term_months < 1:
        raise ValueError("The term must be at least 1 month.")

    maturity = add_months(deposit_date, term_months)
    days_held = (withdraw_date - deposit_date).days
    notes = []
    payments = []  # list of (date, amount)

    if withdraw_date < maturity:
        interest = amount * non_term_rate / 100 * days_held / 365
        payments.append((withdraw_date, interest))
        early = True
        rate_used = non_term_rate
        notes.append(
            "Withdrawn before maturity, so the non-term rate applies to all "
            f"{days_held} days (simple interest, days / 365). The compounding and "
            "payment options do not apply."
        )
    else:
        early = False
        rate_used = fixed_rate
        i = fixed_rate / 100 / 12
        effective = method
        if method == "compound" and payout != "end":
            effective = "simple"
            notes.append(
                "Interest paid out monthly or at the start cannot compound, "
                "so simple interest is used."
            )
        if payout == "monthly":
            for k in range(1, term_months + 1):
                payments.append((add_months(deposit_date, k), amount * i))
        else:
            if effective == "compound":
                term_interest = amount * ((1 + i) ** term_months - 1)
            else:
                term_interest = amount * i * term_months
            pay_date = deposit_date if payout == "begin" else maturity
            payments.append((pay_date, term_interest))
        if withdraw_date > maturity:
            extra_days = (withdraw_date - maturity).days
            extra = amount * non_term_rate / 100 * extra_days / 365
            payments.append((withdraw_date, extra))
            notes.append(
                f"{extra_days} days after maturity earn the non-term rate."
            )

    total_interest = sum(p[1] for p in payments)
    return {
        "maturity": maturity,
        "days_held": days_held,
        "early": early,
        "rate_used": rate_used,
        "payments": payments,
        "total_interest": total_interest,
        "total_received": amount + total_interest,
        "notes": notes,
    }
