"""
WOA Animation
-------------
Visualises whale positions converging towards the global optimum over
iterations.  Works for 2-D search spaces.

Usage
-----
    python woa_animation.py

The animation is displayed interactively and also saved as
'woa_animation.gif' in the same directory.

Dependencies: matplotlib, numpy, woa (local module)
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import LinearSegmentedColormap
from woa import WOA


# ---------------------------------------------------------------------------
# Benchmark functions (2-D versions used for the visualisation)
# ---------------------------------------------------------------------------
def sphere(x):
    return float(np.sum(x ** 2))


def rastrigin(x):
    n = len(x)
    return float(10 * n + np.sum(x ** 2 - 10 * np.cos(2 * np.pi * x)))


FUNCTIONS = {
    "Sphere": {
        "func": sphere,
        "lb": -10,
        "ub": 10,
        "optimum": np.array([0.0, 0.0]),
    },
    "Rastrigin": {
        "func": rastrigin,
        "lb": -5.12,
        "ub": 5.12,
        "optimum": np.array([0.0, 0.0]),
    },
}

# Change this to "Rastrigin" if you prefer
SELECTED_FUNCTION = "Sphere"


# ---------------------------------------------------------------------------
# Build the landscape contour once
# ---------------------------------------------------------------------------
def _make_contour_data(func, lb, ub, resolution=300):
    xs = np.linspace(lb, ub, resolution)
    ys = np.linspace(lb, ub, resolution)
    X, Y = np.meshgrid(xs, ys)
    Z = np.array(
        [[func(np.array([X[r, c], Y[r, c]])) for c in range(resolution)]
         for r in range(resolution)]
    )
    return X, Y, Z


# ---------------------------------------------------------------------------
# Animation builder
# ---------------------------------------------------------------------------
def animate_woa(
    func_name: str = SELECTED_FUNCTION,
    n_whales: int = 30,
    max_iter: int = 100,
    seed: int = 42,
    interval: int = 120,          # ms between frames
    save_gif: bool = True,
    gif_path: str = "woa_animation.gif",
):
    """
    Run WOA on a 2-D benchmark and animate the whale positions.

    Parameters
    ----------
    func_name  : key in FUNCTIONS dict
    n_whales   : population size
    max_iter   : number of iterations to animate
    seed       : random seed
    interval   : delay between frames in ms
    save_gif   : whether to save the animation as a GIF
    gif_path   : output file path for the GIF
    """
    cfg = FUNCTIONS[func_name]
    func, lb, ub, optimum = cfg["func"], cfg["lb"], cfg["ub"], cfg["optimum"]

    # --- Run the algorithm ---
    woa = WOA(
        fitness_func=func,
        dim=2,
        lb=lb,
        ub=ub,
        n_whales=n_whales,
        max_iter=max_iter,
        seed=seed,
    )
    best_pos, best_fit, fitness_history = woa.optimize()
    pos_history = woa.position_history  # list of (n_whales, 2) arrays

    # --- Contour landscape ---
    print("Building contour landscape …")
    X_grid, Y_grid, Z_grid = _make_contour_data(func, lb, ub)
    Z_log = np.log1p(Z_grid)  # log scale for better contrast

    # --- Custom blue-teal colour map ---
    ocean_cmap = LinearSegmentedColormap.from_list(
        "ocean",
        ["#0d1b2a", "#1b4f72", "#2980b9", "#a9cce3", "#d6eaf8"],
    )

    # --- Figure layout ---
    fig = plt.figure(figsize=(14, 6), facecolor="#0d1b2a")
    fig.suptitle(
        f"Whale Optimization Algorithm  –  {func_name} Function",
        color="white",
        fontsize=14,
        fontweight="bold",
        y=0.98,
    )

    # Left: search-space plot
    ax_space = fig.add_axes([0.05, 0.10, 0.52, 0.80])
    ax_space.set_facecolor("#0d1b2a")
    for spine in ax_space.spines.values():
        spine.set_edgecolor("#2980b9")

    # Right: convergence curve
    ax_conv = fig.add_axes([0.63, 0.15, 0.33, 0.70])
    ax_conv.set_facecolor("#0d1b2a")
    for spine in ax_conv.spines.values():
        spine.set_edgecolor("#2980b9")

    # --- Static contour ---
    ax_space.contourf(X_grid, Y_grid, Z_log, levels=60, cmap=ocean_cmap, alpha=0.85)
    ax_space.contour(X_grid, Y_grid, Z_log, levels=20, colors="white", alpha=0.15, linewidths=0.4)

    # Mark global optimum
    ax_space.plot(
        *optimum, marker="*", markersize=14,
        color="#f1c40f", zorder=10, label="Global optimum",
    )

    ax_space.set_xlim(lb, ub)
    ax_space.set_ylim(lb, ub)
    ax_space.set_xlabel("x₁", color="white")
    ax_space.set_ylabel("x₂", color="white")
    ax_space.tick_params(colors="white")
    ax_space.legend(loc="upper right", facecolor="#1b4f72", labelcolor="white", fontsize=8)

    # --- Animated whale scatter ---
    scatter = ax_space.scatter(
        [], [], s=60, zorder=5,
        c=[], cmap="cool", vmin=0, vmax=1,
        edgecolors="white", linewidths=0.4, alpha=0.9,
    )

    # Best-whale marker
    best_dot, = ax_space.plot(
        [], [], marker="D", markersize=10,
        color="#e74c3c", zorder=11, label="Current best",
        markeredgecolor="white", markeredgewidth=0.6,
    )
    ax_space.legend(loc="upper right", facecolor="#1b4f72", labelcolor="white", fontsize=8)

    # Iteration title
    iter_text = ax_space.text(
        0.02, 0.97, "", transform=ax_space.transAxes,
        color="white", fontsize=10, va="top",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#1b4f72", alpha=0.7),
    )

    # --- Convergence axes styling ---
    ax_conv.set_xlim(0, max_iter)
    conv_min = max(min(fitness_history) * 0.5, 1e-15)
    conv_max = max(fitness_history) * 1.5
    ax_conv.set_ylim(conv_min, conv_max)
    ax_conv.set_yscale("log")
    ax_conv.set_xlabel("Iteration", color="white")
    ax_conv.set_ylabel("Best Fitness (log)", color="white")
    ax_conv.set_title("Convergence Curve", color="white", fontsize=10)
    ax_conv.tick_params(colors="white")
    ax_conv.grid(True, color="white", alpha=0.1, linestyle="--")

    conv_line, = ax_conv.plot([], [], color="#2ecc71", linewidth=1.8)
    conv_dot,  = ax_conv.plot([], [], "o", color="#e74c3c", markersize=5)

    # --- Fitness colour normalisation (for scatter colours) ---
    all_fitness = np.array(
        [cfg["func"](p) for snap in pos_history for p in snap]
    )
    f_min, f_max = all_fitness.min(), all_fitness.max() + 1e-15

    # -------------------------------------------------------------------
    # Update function
    # -------------------------------------------------------------------
    def _update(frame):
        positions = pos_history[frame]
        fitnesses = np.array([func(p) for p in positions])
        norm_fit = (fitnesses - f_min) / (f_max - f_min)

        scatter.set_offsets(positions)
        scatter.set_array(norm_fit)

        best_local_idx = np.argmin(fitnesses)
        best_dot.set_data(
            [positions[best_local_idx, 0]],
            [positions[best_local_idx, 1]],
        )

        iter_text.set_text(
            f"Iter: {frame}/{max_iter}\n"
            f"Best: {fitness_history[frame]:.4e}"
        )

        iters = list(range(frame + 1))
        conv_line.set_data(iters, fitness_history[: frame + 1])
        conv_dot.set_data([frame], [fitness_history[frame]])

        return scatter, best_dot, iter_text, conv_line, conv_dot

    # -------------------------------------------------------------------
    # Create animation
    # -------------------------------------------------------------------
    n_frames = len(pos_history)
    ani = animation.FuncAnimation(
        fig,
        _update,
        frames=n_frames,
        interval=interval,
        blit=True,
        repeat=False,
    )

    if save_gif:
        print(f"Saving animation to '{gif_path}' …")
        writer = animation.PillowWriter(fps=max(1, 1000 // interval))
        ani.save(gif_path, writer=writer, dpi=100)
        print("Saved.")

    plt.show()
    return ani


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    animate_woa(
        func_name=SELECTED_FUNCTION,
        n_whales=30,
        max_iter=100,
        seed=42,
        interval=120,
        save_gif=True,
        gif_path="woa_animation.gif",
    )
