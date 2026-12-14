# Profit coefficients (EGP per feddan)
PROFIT = {
    "x1": 4000,   # wheat
    "x2": 3000    # corn
}

# Constraints data: (name, a, b, rhs)  ->  a*x1 + b*x2 <= rhs
CONSTRAINTS = [
    ("Land", 1, 1, 100),
    ("Water", 2, 1, 160),
    ("Labour", 1, 3, 240)
]


def print_model():
    print(f"Maximize Z = {PROFIT['x1']}x1 + {PROFIT['x2']}x2")
    print("Subject to:")

    for name, a, b, rhs in CONSTRAINTS:
        print(f"{name}: {a}x1 + {b}x2 <= {rhs}")

    print("x1 >= 0, x2 >= 0")


if __name__ == "__main__":
    print_model()
