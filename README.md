# Operations Research Project – Farm Profit Maximization

Topic 23: Profit Maximization in Agriculture, solved with Linear Programming (Graphical Method).

## The problem
A farmer has 100 feddans and wants to decide how many feddans of wheat (x1) and corn (x2) to plant to get the maximum profit, with limited land, water and labour.

```
Max Z = 4000x1 + 3000x2
x1 + x2  <= 100   (Land)
2x1 + x2 <= 160   (Water)
x1 + 3x2 <= 240   (Labour)
x1, x2 >= 0
```

**Optimal solution:** 60 feddans wheat, 40 feddans corn → Z = 360,000 EGP

## Files
| File | What it does |
|---|---|
| `data.py` | All the numbers (profit + constraints). Everyone imports from here |
| `constraints.py` | `is_feasible(point)` checks if a point satisfies all constraints |
| `graph.py` | `draw_graph(corners, best)` draws the lines, feasible region and corner points |
| `corners.py` | Finds the corner points *(to do)* |
| `main.py` | Finds the best corner and runs everything *(to do)* |

## How to run
1. Install the libraries:
   ```
   pip install numpy matplotlib
   ```
2. Run any file on its own to test it:
   ```
   python data.py
   python constraints.py
   python graph.py
   ```
3. When main.py is ready, run the whole project with:
   ```
   python main.py
   ```

## Run the web version
1. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
2. Start the app:
   ```
   python app.py
   ```
3. Open http://127.0.0.1:5000 in your browser

The terminal version still works the same way: `python "Optimal Solution.py"`

## Notes
- Don't type the numbers again in your file, import them from `data.py`
- Put your tests under `if __name__ == "__main__":` so they don't run when another file imports yours
- Pull before you push: `git pull` then `git push`