
def read_number(message, default):
    # Ask the user for a positive number.
    # If they just press Enter, use the default value.
    while True:
        text = input(f"{message} [default {default}]: ").strip()

        if text == "":
            return default

        try:
            value = float(text)
        except ValueError:
            print("  Please enter a number.")
            continue

        if value <= 0:
            print("  Please enter a number greater than 0.")
            continue

        # Show 4000 instead of 4000.0
        if value == int(value):
            value = int(value)
        return value


# Profit coefficients (EGP per feddan)
PROFIT = {"x1": 4000, "x2": 3000}

# Constraints: (name, a, b, rhs)  ->  a*x1 + b*x2 <= rhs
DEFAULTS = [
    ("Land", 1, 1, 100),
    ("Water", 2, 1, 160),
    ("Labour", 1, 3, 240),
]

CONSTRAINTS = list(DEFAULTS)


def ask_user():
    # Terminal mode only: ask the 11 questions and store the answers
    # in PROFIT and CONSTRAINTS (the web version never calls this).
    print("=== Farm Profit Problem: enter the data ===")
    print("x1 = feddans of wheat, x2 = feddans of corn\n")

    PROFIT["x1"] = read_number("Profit per feddan of wheat (x1)", 4000)
    PROFIT["x2"] = read_number("Profit per feddan of corn (x2)", 3000)

    CONSTRAINTS.clear()
    for name, a_default, b_default, rhs_default in DEFAULTS:
        print(f"\n{name}:")
        a = read_number(f"  {name} used by 1 feddan of wheat (a)", a_default)
        b = read_number(f"  {name} used by 1 feddan of corn (b)", b_default)
        rhs = read_number(f"  Total {name} available (rhs)", rhs_default)
        CONSTRAINTS.append((name, a, b, rhs))

    print()


def print_model():
    print(f"Maximize Z = {PROFIT['x1']}x1 + {PROFIT['x2']}x2")
    print("Subject to:")

    for name, a, b, rhs in CONSTRAINTS:
        print(f"{name}: {a}x1 + {b}x2 <= {rhs}")

    print("x1 >= 0, x2 >= 0")


if __name__ == "__main__":
    ask_user()
    print_model()