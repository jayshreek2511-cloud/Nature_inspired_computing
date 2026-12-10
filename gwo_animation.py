"""
GWO Animation
-------------
Visualizes Grey Wolf Optimization:
Alpha, Beta, Delta and Omega wolves moving
towards the global optimum.

Usage:
    python gwo_animation.py

Dependencies: numpy, matplotlib, pillow, gwo
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import LinearSegmentedColormap

from gwo import GWO


# -------------------------------------------------
# Benchmark Functions
# -------------------------------------------------

def sphere(x):
    return float(np.sum(x ** 2))


def rastrigin(x):
    n = len(x)
    return float(
        10 * n + np.sum(x ** 2 - 10 * np.cos(2 * np.pi * x))
    )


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

SELECTED_FUNCTION = "Sphere"


# -------------------------------------------------
# Create Contour Data
# -------------------------------------------------

def make_contour_data(func, lb, ub, resolution=200):

    xs = np.linspace(lb, ub, resolution)
    ys = np.linspace(lb, ub, resolution)

    X, Y = np.meshgrid(xs, ys)

    Z = np.array([
        [
            func(np.array([X[r, c], Y[r, c]]))
            for c in range(resolution)
        ]
        for r in range(resolution)
    ])

    return X, Y, Z


# -------------------------------------------------
# GWO Animation
# -------------------------------------------------

def animate_gwo(
    func_name=SELECTED_FUNCTION,
    n_wolves=30,
    max_iter=100,
    seed=42,
    interval=120,
    save_gif=True,
    gif_path="gwo_animation.gif",
):

    # Get selected benchmark function

    cfg = FUNCTIONS[func_name]

    func = cfg["func"]
    lb = cfg["lb"]
    ub = cfg["ub"]
    optimum = cfg["optimum"]


    # -------------------------------------------------
    # Run GWO Algorithm
    # -------------------------------------------------

    gwo = GWO(
        fitness_func=func,
        dim=2,
        lb=lb,
        ub=ub,
        n_wolves=n_wolves,
        max_iter=max_iter,
        seed=seed,
    )

    best_pos, best_fit, fitness_history = gwo.optimize()

    pos_history = gwo.position_history

    fitness_history = np.asarray(fitness_history)


    # -------------------------------------------------
    # Create Contour Landscape
    # -------------------------------------------------

    print("Building GWO contour landscape...")

    X_grid, Y_grid, Z_grid = make_contour_data(
        func, lb, ub
    )

    Z_log = np.log1p(Z_grid)

    ocean_cmap = LinearSegmentedColormap.from_list(
        "ocean",
        [
            "#0d1b2a",
            "#1b4f72",
            "#2980b9",
            "#a9cce3",
            "#d6eaf8",
        ],
    )


    # -------------------------------------------------
    # Create Figure
    # -------------------------------------------------

    fig = plt.figure(
        figsize=(14, 6),
        facecolor="#0d1b2a",
    )

    fig.suptitle(
        f"Grey Wolf Optimizer - {func_name} Function",
        color="white",
        fontsize=14,
        fontweight="bold",
    )

    # Search space

    ax_space = fig.add_axes(
        [0.05, 0.10, 0.52, 0.80]
    )

    ax_space.set_facecolor("#0d1b2a")

    for spine in ax_space.spines.values():
        spine.set_edgecolor("#2980b9")

    # Convergence graph

    ax_conv = fig.add_axes(
        [0.63, 0.15, 0.33, 0.70]
    )

    ax_conv.set_facecolor("#0d1b2a")

    for spine in ax_conv.spines.values():
        spine.set_edgecolor("#2980b9")


    # -------------------------------------------------
    # Draw Contour
    # -------------------------------------------------

    ax_space.contourf(
        X_grid,
        Y_grid,
        Z_log,
        levels=60,
        cmap=ocean_cmap,
        alpha=0.85,
    )

    ax_space.contour(
        X_grid,
        Y_grid,
        Z_log,
        levels=20,
        colors="white",
        alpha=0.15,
        linewidths=0.4,
    )


    # Global optimum

    ax_space.plot(
        *optimum,
        marker="*",
        markersize=16,
        color="#f1c40f",
        label="Global Optimum",
        zorder=10,
    )

    ax_space.set_xlim(lb, ub)
    ax_space.set_ylim(lb, ub)

    ax_space.set_xlabel("X1", color="white")
    ax_space.set_ylabel("X2", color="white")

    ax_space.tick_params(colors="white")


    # -------------------------------------------------
    # Initialize Wolves
    # -------------------------------------------------

    scatter = ax_space.scatter(
        [],
        [],
        s=55,
        c=[],
        cmap="cool",
        vmin=0,
        vmax=1,
        edgecolors="white",
        linewidths=0.5,
        alpha=0.9,
        label="Omega Wolves",
        zorder=5,
    )


    # Alpha Wolf

    alpha_dot, = ax_space.plot(
        [],
        [],
        marker="*",
        color="red",
        markersize=15,
        linestyle="None",
        label="Alpha Wolf",
        zorder=15,
    )


    # Beta Wolf

    beta_dot, = ax_space.plot(
        [],
        [],
        marker="s",
        color="orange",
        markersize=10,
        linestyle="None",
        label="Beta Wolf",
        zorder=14,
    )


    # Delta Wolf

    delta_dot, = ax_space.plot(
        [],
        [],
        marker="^",
        color="yellow",
        markersize=10,
        linestyle="None",
        label="Delta Wolf",
        zorder=13,
    )


    # Best solution marker

    best_dot, = ax_space.plot(
        [],
        [],
        marker="D",
        color="#e74c3c",
        markersize=9,
        linestyle="None",
        label="Current Best",
        zorder=12,
    )


    # Legend

    ax_space.legend(
        loc="upper right",
        facecolor="#1b4f72",
        labelcolor="white",
        fontsize=8,
    )


    # Iteration information

    iter_text = ax_space.text(
        0.02,
        0.97,
        "",
        transform=ax_space.transAxes,
        color="white",
        fontsize=10,
        va="top",
        bbox=dict(
            boxstyle="round,pad=0.3",
            facecolor="#1b4f72",
            alpha=0.7,
        ),
    )


    # -------------------------------------------------
    # Convergence Graph
    # -------------------------------------------------

    positive_history = np.maximum(
        fitness_history, 1e-300
    )

    conv_min = max(
        np.min(positive_history) * 0.5,
        1e-300,
    )

    conv_max = max(
        np.max(positive_history) * 1.5,
        conv_min * 10,
    )

    ax_conv.set_xlim(0, max_iter)
    ax_conv.set_ylim(conv_min, conv_max)

    ax_conv.set_yscale("log")

    ax_conv.set_xlabel(
        "Iteration",
        color="white",
    )

    ax_conv.set_ylabel(
        "Best Fitness (Log Scale)",
        color="white",
    )

    ax_conv.set_title(
        "GWO Convergence Curve",
        color="white",
        fontsize=10,
    )

    ax_conv.tick_params(colors="white")

    ax_conv.grid(
        True,
        color="white",
        alpha=0.1,
        linestyle="--",
    )

    conv_line, = ax_conv.plot(
        [],
        [],
        color="#2ecc71",
        linewidth=1.8,
    )

    conv_dot, = ax_conv.plot(
        [],
        [],
        "o",
        color="#e74c3c",
        markersize=5,
    )


    # -------------------------------------------------
    # Fitness Normalization
    # -------------------------------------------------

    all_fitness = np.array([
        func(p)
        for snapshot in pos_history
        for p in snapshot
    ])

    f_min = all_fitness.min()
    f_max = all_fitness.max()

    if f_max == f_min:
        f_max = f_min + 1e-15


    # -------------------------------------------------
    # Animation Update Function
    # -------------------------------------------------

    def _update(frame):

        positions = pos_history[frame]

        fitnesses = np.array([
            func(p) for p in positions
        ])

        norm_fit = (
            (fitnesses - f_min) / (f_max - f_min)
        )

        # Update Omega population scatter

        scatter.set_offsets(positions)
        scatter.set_array(norm_fit)


        # Rank wolves according to fitness

        ranked_idx = np.argsort(fitnesses)


        # Identify Alpha, Beta and Delta

        alpha_pos = positions[ranked_idx[0]]
        beta_pos = positions[ranked_idx[1]]
        delta_pos = positions[ranked_idx[2]]


        # Update leader positions

        alpha_dot.set_data(
            [alpha_pos[0]],
            [alpha_pos[1]],
        )

        beta_dot.set_data(
            [beta_pos[0]],
            [beta_pos[1]],
        )

        delta_dot.set_data(
            [delta_pos[0]],
            [delta_pos[1]],
        )


        # Update current best marker

        best_dot.set_data(
            [alpha_pos[0]],
            [alpha_pos[1]],
        )


        # Update iteration information

        iter_text.set_text(
            f"Iteration: {frame}/{len(pos_history)-1}\n"
            f"Best Fitness: {fitness_history[frame]:.4e}"
        )


        # Update convergence curve

        iters = list(range(frame + 1))

        conv_line.set_data(
            iters,
            positive_history[:frame + 1],
        )

        conv_dot.set_data(
            [frame],
            [positive_history[frame]],
        )


        return (
            scatter,
            best_dot,
            alpha_dot,
            beta_dot,
            delta_dot,
            iter_text,
            conv_line,
            conv_dot,
        )


    # -------------------------------------------------
    # Create Animation
    # -------------------------------------------------

    n_frames = len(pos_history)

    ani = animation.FuncAnimation(
        fig,
        _update,
        frames=n_frames,
        interval=interval,
        blit=True,
        repeat=False,
    )


    # -------------------------------------------------
    # Save GIF
    # -------------------------------------------------

    if save_gif:

        print(f"Saving animation to '{gif_path}'...")

        writer = animation.PillowWriter(
            fps=max(1, 1000 // interval)
        )

        ani.save(
            gif_path,
            writer=writer,
            dpi=100,
        )

        print("GWO animation saved successfully!")


    # Display animation

    plt.show()

    return ani


# -------------------------------------------------
# Main Program
# -------------------------------------------------

if __name__ == "__main__":

    animate_gwo(
        func_name=SELECTED_FUNCTION,
        n_wolves=30,
        max_iter=100,
        seed=42,
        interval=120,
        save_gif=True,
        gif_path="gwo_animation.gif",
    )
    