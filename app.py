import base64
import importlib
import math
from io import BytesIO
from threading import Lock

import matplotlib
matplotlib.use("Agg")  # draw without opening a window (must come before graph.py)

from flask import Flask, render_template, request
from scipy.optimize import linprog

from corners import find_corners
from data import DEFAULTS, PROFIT
from graph import draw_graph

# The file name has a space, so a normal "import" can't be used
best_corner = importlib.import_module("Optimal Solution").best_corner

app = Flask(__name__)
graph_lock = Lock()  # matplotlib can only draw one graph at a time


def default_form():
    form = {"profit_x1": PROFIT["x1"], "profit_x2": PROFIT["x2"]}
    for name, a, b, rhs in DEFAULTS:
        form[f"{name}_a"] = a
        form[f"{name}_b"] = b
        form[f"{name}_rhs"] = rhs
    return form


def parse_number(text):
    # Same rules as read_number() in data.py. Returns (value, error).
    if text == "":
        return None, "Please fill in this field."
    try:
        value = float(text)
    except ValueError:
        return None, "Please enter a number."
    if not math.isfinite(value):
        return None, "Please enter a number."
    if value <= 0:
        return None, "Must be greater than 0."
    return (int(value) if value == int(value) else value), None


@app.template_filter("num")
def format_number(value, decimals=6):
    # 360000 -> 360,000   and   45.500000 -> 45.5
    text = f"{value:,.{decimals}f}"
    return text.rstrip("0").rstrip(".") if "." in text else text


def solve(profit, constraints):
    corners = find_corners(constraints)
    best, max_profit = best_corner(corners, profit, constraints)

    # Same linprog check as best_corner(), which only prints its result
    res = linprog(
        [-profit["x1"], -profit["x2"]],
        A_ub=[[a, b] for _, a, b, _ in constraints],
        b_ub=[rhs for _, _, _, rhs in constraints],
        bounds=[(0, None), (0, None)],
        method="highs",
    )
    check = None
    if res.success:
        # Corners are rounded to 6 decimals, so allow that much difference
        tolerance = 1e-6 * (profit["x1"] + profit["x2"])
        check = {
            "x1": res.x[0],
            "x2": res.x[1],
            "z": -res.fun,
            "matches": math.isclose(-res.fun, max_profit, rel_tol=1e-6, abs_tol=tolerance),
        }

    picture = BytesIO()
    with graph_lock:
        draw_graph(corners, best, constraints, output=picture)

    return {
        "profit": profit,
        "constraints": constraints,
        "rows": [
            {"x1": x1, "x2": x2, "z": profit["x1"] * x1 + profit["x2"] * x2, "best": (x1, x2) == best}
            for x1, x2 in corners
        ],
        "best": best,
        "max_profit": max_profit,
        "check": check,
        "graph": base64.b64encode(picture.getvalue()).decode("ascii"),
    }


@app.route("/", methods=["GET", "POST"])
def index():
    form = default_form()
    errors = {}
    message = None
    result = None

    if request.method == "POST":
        values = {}
        for field in form:
            form[field] = request.form.get(field, "").strip()
            values[field], error = parse_number(form[field])
            if error:
                errors[field] = error

        if errors:
            message = "Please check the highlighted fields. Every value must be a number greater than 0."
        else:
            profit = {"x1": values["profit_x1"], "x2": values["profit_x2"]}
            constraints = [
                (name, values[f"{name}_a"], values[f"{name}_b"], values[f"{name}_rhs"])
                for name, _, _, _ in DEFAULTS
            ]
            try:
                result = solve(profit, constraints)
            except (ArithmeticError, ValueError):
                message = "These numbers are too large or too small to solve. Please try more realistic values."

    return render_template(
        "index.html",
        form=form,
        errors=errors,
        message=message,
        result=result,
        names=[name for name, _, _, _ in DEFAULTS],
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
