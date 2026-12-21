from scipy.optimize import linprog
from data import PROFIT, CONSTRAINTS
from corners import find_corners
from graph import draw_graph


def best_corner(corners):
    best_pt = None
    max_profit = float("-inf")

    print("Corner Points Evaluation:")
    for x1, x2 in corners:
        profit = PROFIT["x1"] * x1 + PROFIT["x2"] * x2
        print(f"  Point ({x1}, {x2}) -> Z = {profit:,.0f} EGP")
        if profit > max_profit:
            max_profit = profit
            best_pt = (x1, x2)

    print(f"\nOptimal Corner: {best_pt} with Max Profit = {max_profit:,.0f} EGP")

    c = [-PROFIT["x1"], -PROFIT["x2"]]
    A_ub = [[a, b] for _, a, b, _ in CONSTRAINTS]
    b_ub = [rhs for _, _, _, rhs in CONSTRAINTS]
    bounds = [(0, None), (0, None)]

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")

    if res.success:
        lp_x1, lp_x2 = round(res.x[0], 6), round(res.x[1], 6)
        lp_profit = round(-res.fun, 6)
        print(f"linprog Verification -> x1 = {lp_x1:g}, x2 = {lp_x2:g}, Max Profit = {lp_profit:,.0f} EGP")
    else:
        print("linprog failed to find an optimal solution:", res.message)

    return best_pt, max_profit


if __name__ == "__main__":
    corners = find_corners()
    best, max_profit = best_corner(corners)
    draw_graph(corners, best)