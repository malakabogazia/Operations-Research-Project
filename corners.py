from itertools import combinations
from data import CONSTRAINTS, ask_user
from constraints import is_feasible


def intersect(line1, line2):
    """
    Solves the 2x2 system:
        a1*x1 + b1*x2 = c1
        a2*x1 + b2*x2 = c2
    Returns (x1, x2) or None if the lines are parallel.
    """
    _, a1, b1, c1 = line1
    _, a2, b2, c2 = line2

    det = a1 * b2 - a2 * b1
    if abs(det) < 1e-9:
        return None

    x1 = round((c1 * b2 - c2 * b1) / det, 6) + 0.0
    x2 = round((a1 * c2 - a2 * c1) / det, 6) + 0.0

    x1 = int(x1) if x1 == int(x1) else x1
    x2 = int(x2) if x2 == int(x2) else x2
    return (x1, x2)


def find_corners(constraints=None):
    """
    Finds all feasible corner points by intersecting every pair of boundary lines
    (including x1 = 0 and x2 = 0) and keeping only those accepted by is_feasible().
    """
    if constraints is None:
        constraints = CONSTRAINTS

    lines = list(constraints) + [
        ("x1=0", 1, 0, 0),
        ("x2=0", 0, 1, 0),
    ]

    corners = []
    for line1, line2 in combinations(lines, 2):
        pt = intersect(line1, line2)
        if pt is not None and is_feasible(pt, constraints) and pt not in corners:
            corners.append(pt)

    return corners


if __name__ == "__main__":
    ask_user()
    print("Feasible corner points:")
    for point in find_corners():
        print(point)
