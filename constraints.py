from data import CONSTRAINTS, ask_user


def is_feasible(point, constraints=None):
    if constraints is None:
        constraints = CONSTRAINTS

    x1, x2 = point

    if x1 < 0 or x2 < 0:
        return False

    for name, a, b, rhs in constraints:
        # Corners are rounded to 6 decimals, so the allowed error grows with a and b
        if a * x1 + b * x2 > rhs + 1e-6 * (1 + a + b):
            return False

    return True


if __name__ == "__main__":
    ask_user()
    # Test 1: Feasible point
    print("Test 1:", is_feasible((60, 40)))

    # Test 2: Infeasible point
    print("Test 2:", is_feasible((90, 20)))
