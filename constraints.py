from data import CONSTRAINTS


def is_feasible(point):
    x1, x2 = point

    if x1 < 0 or x2 < 0:
        return False

    for name, a, b, rhs in CONSTRAINTS:
        if a * x1 + b * x2 > rhs + 1e-6:
            return False

    return True


if __name__ == "__main__":
    # Test 1: Feasible point
    print("Test 1:", is_feasible((60, 40)))

    # Test 2: Infeasible point
    print("Test 2:", is_feasible((90, 20)))
