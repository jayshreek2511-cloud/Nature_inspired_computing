"""Run identical 30-run WOA and GWO benchmark experiments."""

import argparse
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from benchmark_functions import BENCHMARKS
from gwo import GWO
from woa import WOA


PROJECT_ROOT = Path(__file__).resolve().parent
RESULTS_DIR = PROJECT_ROOT / "results"
GRAPHS_DIR = RESULTS_DIR / "graphs"


def summarize(values):
    values = np.asarray(values, dtype=float)
    return {
        "Average Fitness": float(np.mean(values)),
        "Best Fitness": float(np.min(values)),
        "Standard Deviation": float(np.std(values, ddof=1) if len(values)>1 else np.nan),
    }


def run_experiment(
    function_name="Sphere",
    dim=30,
    population_size=30,
    max_iter=500,
    runs=30,
    base_seed=42,
):
    if function_name not in BENCHMARKS:
        raise ValueError(
            f"Unknown benchmark '{function_name}'. "
            f"Choose from: {', '.join(BENCHMARKS)}"
        )
    if dim < 2:
        raise ValueError("Dimension must be at least 2.")
    if population_size < 3:
        raise ValueError("Population size must be at least 3.")
    if max_iter < 1 or runs < 1:
        raise ValueError("Iterations and runs must be positive.")

    benchmark = BENCHMARKS[function_name]
    objective = benchmark["function"]
    lb = benchmark["lb"]
    ub = benchmark["ub"]

    algorithm_histories = {"WOA": [], "GWO": []}
    algorithm_fitnesses = {"WOA": [], "GWO": []}
    algorithm_times = {"WOA": [], "GWO": []}

    for run_index in range(runs):
        seed = base_seed + run_index

        woa = WOA(
            fitness_func=objective,
            dim=dim,
            lb=lb,
            ub=ub,
            n_whales=population_size,
            max_iter=max_iter,
            seed=seed,
        )
        start = time.perf_counter()
        _, woa_fitness, woa_history = woa.optimize()
        algorithm_times["WOA"].append(time.perf_counter() - start)
        algorithm_fitnesses["WOA"].append(woa_fitness)
        algorithm_histories["WOA"].append(np.asarray(woa_history, dtype=float))

        gwo = GWO(
            fitness_func=objective,
            dim=dim,
            lb=lb,
            ub=ub,
            n_wolves=population_size,
            max_iter=max_iter,
            seed=seed,
        )
        start = time.perf_counter()
        _, gwo_fitness, gwo_history = gwo.optimize()
        algorithm_times["GWO"].append(time.perf_counter() - start)
        algorithm_fitnesses["GWO"].append(gwo_fitness)
        algorithm_histories["GWO"].append(np.asarray(gwo_history, dtype=float))

    summary_rows = []
    detailed_rows = []
    mean_histories = {}

    for algorithm in ("WOA", "GWO"):
        fitness_values = algorithm_fitnesses[algorithm]
        times = algorithm_times[algorithm]
        metrics = summarize(fitness_values)
        summary_rows.append({
            "Benchmark": function_name,
            "Algorithm": algorithm,
            "Runs": runs,
            "Dimension": dim,
            "Population": population_size,
            "Iterations": max_iter,
            **metrics,
            "Average Execution Time": float(np.mean(times)),
            "Total Execution Time": float(np.sum(times)),
        })

        histories = np.vstack(algorithm_histories[algorithm])
        mean_histories[algorithm] = np.mean(np.minimum.accumulate(histories, axis=1), axis=0)

        for run_index, (fitness, elapsed) in enumerate(zip(fitness_values, times), start=1):
            detailed_rows.append({
                "Benchmark": function_name,
                "Run": run_index,
                "Algorithm": algorithm,
                "Fitness": fitness,
                "Execution Time": elapsed,
                "Seed": base_seed + run_index - 1,
            })

    return {
        "summary": pd.DataFrame(summary_rows),
        "details": pd.DataFrame(detailed_rows),
        "mean_histories": mean_histories,
        "settings": {
            "function_name": function_name,
            "dim": dim,
            "population_size": population_size,
            "max_iter": max_iter,
            "runs": runs,
            "base_seed": base_seed,
        },
    }


def generate_graphs(result, output_dir=GRAPHS_DIR):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    settings = result["settings"]
    benchmark = settings["function_name"]
    details = result["details"]

    fig, ax = plt.subplots(figsize=(9, 5))
    for algorithm in ("WOA", "GWO"):
        history = result["mean_histories"][algorithm]
        ax.plot(np.arange(len(history)), history, label=algorithm)
    ax.set_title(f"Average Convergence - {benchmark}")
    ax.set_xlabel("Iteration")
    ax.set_ylabel("Mean Best Fitness")
    ax.set_yscale("symlog", linthresh=1e-15)
    ax.grid(True, alpha=0.3)
    ax.legend()
    convergence_path = output_dir / f"{benchmark.lower()}_convergence.png"
    fig.tight_layout()
    fig.savefig(convergence_path, dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    fitness_data = [
        details.loc[details["Algorithm"] == algorithm, "Fitness"].to_numpy()
        for algorithm in ("WOA", "GWO")
    ]
    ax.boxplot(fitness_data, tick_labels=["WOA", "GWO"], showmeans=True, patch_artist=True)
    for patch, color in zip(ax.patches, ["tab:blue", "tab:orange"]):
        patch.set_facecolor(color)
    ax.set_title(f"Fitness Distribution over {settings['runs']} Runs - {benchmark}")
    ax.set_ylabel("Final fitness")
    ax.set_yscale("symlog", linthresh=1e-15)
    ax.grid(True, axis="y", alpha=0.3)
    boxplot_path = output_dir / f"{benchmark.lower()}_fitness_boxplot.png"
    fig.tight_layout()
    fig.savefig(boxplot_path, dpi=150)
    plt.close(fig)

    summary = result["summary"]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(
        summary["Algorithm"],
        summary["Average Execution Time"],
        color=["tab:blue", "tab:orange"],
    )
    ax.set_title(f"Average Execution Time - {benchmark}")
    ax.set_ylabel("Seconds")
    ax.grid(True, axis="y", alpha=0.3)
    time_path = output_dir / f"{benchmark.lower()}_execution_time.png"
    fig.tight_layout()
    fig.savefig(time_path, dpi=150)
    plt.close(fig)

    return {
        "convergence": convergence_path,
        "boxplot": boxplot_path,
        "execution_time": time_path,
    }


def save_results(result, output_dir=RESULTS_DIR):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    summary_path = output_dir / "comparison_summary.csv"
    details_path = output_dir / "comparison_details.csv"
    result["summary"].to_csv(summary_path, index=False)
    result["details"].to_csv(details_path, index=False)
    return summary_path, details_path


def run_all_benchmarks(
    dim=30,
    population_size=30,
    max_iter=500,
    runs=30,
    base_seed=42,
):
    summaries = []
    details = []
    graph_results = {}

    for function_name in BENCHMARKS:
        result = run_experiment(
            function_name=function_name,
            dim=dim,
            population_size=population_size,
            max_iter=max_iter,
            runs=runs,
            base_seed=base_seed,
        )
        summaries.append(result["summary"])
        details.append(result["details"])
        graph_results[function_name] = generate_graphs(result)

    combined = {
        "summary": pd.concat(summaries, ignore_index=True),
        "details": pd.concat(details, ignore_index=True),
    }
    save_results(combined)
    return combined, graph_results


def main():
    parser = argparse.ArgumentParser(description="Compare WOA and GWO.")
    parser.add_argument("--function", choices=BENCHMARKS)
    parser.add_argument("--all", action="store_true", help="Run all four benchmark functions")
    parser.add_argument("--dim", type=int, default=30)
    parser.add_argument("--population", type=int, default=30)
    parser.add_argument("--iterations", type=int, default=500)
    parser.add_argument("--runs", type=int, default=30)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    if args.all:
        combined, graph_results = run_all_benchmarks(
            dim=args.dim,
            population_size=args.population,
            max_iter=args.iterations,
            runs=args.runs,
            base_seed=args.seed,
        )
        print(combined["summary"].to_string(index=False))
        summary_path = RESULTS_DIR / "comparison_summary.csv"
        details_path = RESULTS_DIR / "comparison_details.csv"
        for function_name, graph_paths in graph_results.items():
            for name, path in graph_paths.items():
                print(f"Saved {function_name} {name} graph: {path}")
    else:
        function_name = args.function or "Sphere"
        result = run_experiment(
            function_name=function_name,
            dim=args.dim,
            population_size=args.population,
            max_iter=args.iterations,
            runs=args.runs,
            base_seed=args.seed,
        )
        print(result["summary"].to_string(index=False))
        summary_path, details_path = save_results(result)
        graph_paths = generate_graphs(result)
        for name, path in graph_paths.items():
            print(f"Saved {name} graph: {path}")

    print(f"\nSaved summary: {summary_path}")
    print(f"Saved run details: {details_path}")


if __name__ == "__main__":
    main()
