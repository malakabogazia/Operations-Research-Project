import numpy as np
import matplotlib.pyplot as plt
from data import CONSTRAINTS


def draw_graph(corners, best):
    # x1 values: 400 points from 0 to 120 (the horizontal axis)
    x1 = np.linspace(0, 120, 400)

    # Start very high; each line can only push it lower
    upper = np.full_like(x1, 1000.0)

    # Draw each constraint line: a*x1 + b*x2 = rhs  ->  x2 = (rhs - a*x1) / b
    for name, a, b, rhs in CONSTRAINTS:
        x2 = (rhs - a * x1) / b
        plt.plot(x1, x2, label=f"{name}: {a}x1 + {b}x2 = {rhs}")
        upper = np.minimum(upper, x2)

    # Shade the feasible region: below all lines, and x2 >= 0
    upper = np.clip(upper, 0, None)
    plt.fill_between(x1, 0, upper, alpha=0.3, label="Feasible region")

    # Mark the corner points
    for x, y in corners:
        plt.scatter(x, y, color="black")
        plt.annotate(f"({x}, {y})", (x, y), textcoords="offset points", xytext=(5, 5))

    # Mark the optimal point
    plt.scatter(best[0], best[1], color="red", s=120, label=f"Optimal {best}")

    # Axes, title, save and show
    plt.xlim(0, 120)
    plt.ylim(0, 170)
    plt.xlabel("x1 (feddans of wheat)")
    plt.ylabel("x2 (feddans of corn)")
    plt.title("Feasible Region - Farm Profit Problem")
    plt.legend()
    plt.grid(True)
    plt.savefig("graph.png")
    plt.show()


if __name__ == "__main__":
    # Test values until person 4's corners function is ready
    corners = [(0, 0), (80, 0), (60, 40), (30, 70), (0, 80)]
    best = (60, 40)
    draw_graph(corners, best)