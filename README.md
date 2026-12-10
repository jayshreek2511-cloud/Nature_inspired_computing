# Nature-Inspired Computing — WOA & GWO Comparison

A comparative study of two nature-inspired metaheuristic optimisation algorithms:
- **WOA** — Whale Optimization Algorithm (Member 1)
- **GWO** — Grey Wolf Optimizer (Member 2)
- **Dashboard** — Benchmarking, comparison graphs, Streamlit dashboard (Member 3)

---

## Member 1 — WOA Implementation

### Files
| File | Description |
|------|-------------|
| `woa.py` | Complete WOA algorithm class |
| `woa_animation.py` | Animated visualisation (Matplotlib + GIF export) |
| `woa_website/` | Standalone HTML explainer website |

### Algorithm
Based on: *Mirjalili, S. & Lewis, A. (2016). The Whale Optimization Algorithm. Advances in Engineering Software, 95, 51–67.*

The WOA models three humpback whale hunting behaviours:
1. **Encircling prey** — exploitation toward the best solution
2. **Spiral bubble-net** — logarithmic spiral path around the best solution
3. **Random search** — exploration via random whale targeting

### Usage

```python
from woa import WOA
import numpy as np

def sphere(x):
    return float(np.sum(x ** 2))

woa = WOA(
    fitness_func=sphere,
    dim=30,
    lb=-10,
    ub=10,
    n_whales=30,
    max_iter=500,
    seed=42,
)

best_pos, best_fit, history = woa.optimize()
print(f"Best fitness: {best_fit:.4e}")
```

### Animation

```python
from woa_animation import animate_woa
animate_woa(func_name="Sphere", n_whales=30, max_iter=100, save_gif=True)
```

### Website
Open `woa_website/index.html` in any browser — no server required.

---

## Requirements

```
numpy
matplotlib
Pillow
streamlit        # for Member 3 dashboard
```

Install with:
```bash
pip install numpy matplotlib Pillow streamlit
```
---

## Member 2 – GWO Implementation

### Files

| File | Description |
|---|---|
| `gwo.py` | Complete Grey Wolf Optimizer algorithm |
| `gwo_animation.py` | Animated visualisation of wolf movement (Matplotlib + GIF export) |
| `gwo_animation.gif` | Generated GWO animation |
| `test_gwo.py` | Testing the GWO algorithm |

### Algorithm

The Grey Wolf Optimizer (GWO) is inspired by the leadership hierarchy and hunting behaviour of grey wolves.

It uses four groups:

1. **Alpha** – Best solution.
2. **Beta** – Second-best solution.
3. **Delta** – Third-best solution.
4. **Omega** – Remaining wolves that follow the leaders.

The wolves update their positions based on Alpha, Beta and Delta to find the optimal solution.

### Usage

Run the GWO algorithm using:

```python
from gwo import GWO
import numpy as np

def sphere(x):
    return float(np.sum(x ** 2))

gwo = GWO(
    fitness_func=sphere,
    dim=30,
    lb=-10,
    ub=10,
    n_wolves=30,
    max_iter=100,
    seed=42
)

best_pos, best_fit, history = gwo.optimize()

print("Best fitness:", best_fit)

### **Animation**

To generate and view the GWO animation, run:

```bash
python gwo_animation.py
```

The animation visualizes the movement of wolves towards the optimal solution, highlighting the Alpha, Beta and Delta leaders along with the convergence curve.

The generated animation is saved as `gwo_animation.gif`.

### Requirements

Install the required Python libraries:

```bash
pip install numpy matplotlib
```
