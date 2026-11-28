"""Terminal version of the interest calculator (works in Google Colab too).

Run:  python calculator_terminal.py
"""

from interest import compound_interest, simple_interest


def read_number(prompt, minimum=0.0):
    """Ask until the user types a valid number >= minimum."""
    while True:
        text = input(prompt).strip().replace(",", "").replace("_", "")
        try:
            value = float(text)
        except ValueError:
            print("  Please type a number, for example 100000000.")
            continue
        if value < minimum:
            print(f"  The number must be at least {minimum}.")
            continue
        return value


def main():
    print("Interest calculator (simple and compound)")
    print("-" * 41)
    while True:
        c = read_number("Deposit C (VND): ")
        rate = read_number("Interest rate i (% per period, e.g. 1 for 1%): ")
        n = read_number("Term n (number of periods, e.g. 3 months): ")

        i = rate / 100
        a = simple_interest(c, i, n)
        b = compound_interest(c, i, n)

        print()
        print(f"Simple interest    A = {a:,.0f} VND  (interest earned: {a - c:,.0f})")
        print(f"Compound interest  B = {b:,.0f} VND  (interest earned: {b - c:,.0f})")
        print(f"Compound earns {b - a:,.0f} VND more than simple.")
        print()

        if input("Calculate again? (y/n): ").strip().lower() != "y":
            break
        print()


if __name__ == "__main__":
    main()
