"""Streamlit dashboard for interactive WOA/GWO benchmark experiments."""

from pathlib import Path

import streamlit as st
from PIL import Image

from benchmark_functions import BENCHMARKS
from comparison import generate_graphs, run_experiment, save_results


PROJECT_DIR = Path(__file__).resolve().parent
WOA_GIF = PROJECT_DIR / "woa_animation.gif"
GWO_GIF = PROJECT_DIR / "gwo_animation.gif"

with Image.open(WOA_GIF) as animation_gif:
    ANIMATION_FRAME_COUNT = animation_gif.n_frames


def load_animation_frame(gif_path, frame_index):
    with Image.open(gif_path) as animation_gif:
        animation_gif.seek(frame_index)
        return animation_gif.convert("RGB")


st.set_page_config(page_title="WOA vs GWO Comparison")
st.title("Nature-Inspired Optimisation: WOA vs GWO")
st.caption(
    "Compare benchmark performance and view WOA/GWO search animations."
)


@st.dialog("Full WOA animation")
def show_full_woa_animation():
    st.image(str(WOA_GIF), width="stretch")


@st.dialog("Full GWO animation")
def show_full_gwo_animation():
    st.image(str(GWO_GIF), width="stretch")


overview_tab, woa_tab, gwo_tab, benchmark_tab, applications_tab = st.tabs(
    [
        "Project overview",
        "WOA animation",
        "GWO animation",
        "Benchmark comparison",
        "Real-world applications",
    ]
)

with st.sidebar:
    st.header("Experiment settings")
    function_name = st.selectbox("Benchmark function", list(BENCHMARKS))
    dim = st.slider("Dimension", min_value=2, max_value=100, value=30)
    population = st.slider("Population size", min_value=3, max_value=100, value=30)
    iterations = st.slider("Maximum iterations", min_value=10, max_value=1000, value=500)
    runs = st.slider("Independent runs", min_value=1, max_value=100, value=30)
    base_seed = st.number_input("Base random seed", min_value=0, value=42, step=1)
    run_button = st.button("Run simulation", type="primary")
    st.divider()
    st.subheader("Animation controls")
    if "animation_frame" not in st.session_state:
        st.session_state.animation_frame = 0

    def step_animation_frame(direction):
        st.session_state.animation_frame = (
            st.session_state.animation_frame + direction
        ) % ANIMATION_FRAME_COUNT

    previous_col, next_col = st.columns(2)
    with previous_col:
        st.button(
            "Previous frame",
            on_click=step_animation_frame,
            args=(-1,),
            width="stretch",
        )
    with next_col:
        st.button(
            "Next frame",
            on_click=step_animation_frame,
            args=(1,),
            width="stretch",
        )
    animation_frame = st.slider(
        "Frame / iteration",
        min_value=0,
        max_value=ANIMATION_FRAME_COUNT - 1,
        step=1,
        key="animation_frame",
    )
    st.caption("Use the slider or step buttons to pause and inspect each iteration.")


@st.cache_data(show_spinner=False)
def cached_experiment(function_name, dim, population, iterations, runs, base_seed):
    return run_experiment(
        function_name=function_name,
        dim=dim,
        population_size=population,
        max_iter=iterations,
        runs=runs,
        base_seed=base_seed,
    )


with benchmark_tab:
    st.write(
        "Both algorithms use the same benchmark, dimension, bounds, population, "
        "iteration count, and per-run seeds."
    )
    if run_button:
        with st.spinner("Running WOA and GWO..."):
            result = cached_experiment(
                function_name, dim, population, iterations, runs, base_seed
            )
            save_results(result)
            graph_paths = generate_graphs(result)

        st.subheader("Summary statistics")
        st.dataframe(result["summary"][["Algorithm","Average Fitness","Best Fitness","Standard Deviation","Average Execution Time"]].rename(columns={"Average Fitness":"Mean","Best Fitness":"Best","Standard Deviation":"SD","Average Execution Time":"Mean (s)"}).style.format(precision=4, formatter={k: "{:.4g}" for k in ["Mean","Best","SD","Mean (s)"]}), hide_index=True, width="stretch")

        col1, col2 = st.columns(2)
        with col1:
            st.metric(
                "Better Average Fitness",
                result["summary"].sort_values("Average Fitness").iloc[0]["Algorithm"],
            )
        with col2:
            faster = result["summary"].sort_values("Average Execution Time").iloc[0]
            st.metric("Faster Algorithm", faster["Algorithm"])

        st.subheader("Convergence")
        st.image(str(graph_paths["convergence"]), width="stretch")
        st.subheader("Fitness distribution")
        st.image(str(graph_paths["boxplot"]), width="stretch")
        st.subheader("Execution time")
        st.image(str(graph_paths["execution_time"]), width="stretch")

        st.subheader("Detailed run results")
        st.dataframe(result["details"], width="stretch")

        csv = result["details"].to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download detailed CSV",
            csv,
            file_name=f"{function_name.lower()}_comparison.csv",
            mime="text/csv",
        )
    else:
        st.info("Choose settings in the sidebar, then click **Run simulation**.")

with woa_tab:
    st.subheader("Whale Optimization Algorithm")
    st.caption(
        f"2D Sphere run — frame {animation_frame} of "
        f"{ANIMATION_FRAME_COUNT - 1}. Whales and the current best solution."
    )
    st.image(load_animation_frame(WOA_GIF, animation_frame), width="stretch")
    if st.button("View full animation", key="view-full-woa"):
        show_full_woa_animation()
    st.markdown(
        """
        **How WOA works**

        1. Initialize whales randomly and identify the current best solution (the prey).
        2. Reduce `a` from 2 toward 0; calculate `A = 2ar₁ − a` and `C = 2r₂`.
        3. Depending on random choices, each whale encircles the best solution,
           explores around a randomly selected whale, or follows a spiral path.
        4. Keep positions within the search bounds, evaluate them, and update the
           best solution.
        """
    )
    st.latex(r"D = |C \cdot X^* - X|,\qquad X_{\mathrm{new}} = X^* - A \cdot D")
    st.latex(
        r"D' = |X^* - X|,\qquad "
        r"X_{\mathrm{new}} = D'e^{b\ell}\cos(2\pi\ell) + X^*"
    )
    st.caption(
        "The first equation is used for encircling; the second describes "
        "the spiral bubble-net update."
    )
    st.markdown(
        """
        **Symbol legend**

        - `X`: current whale position; `X*`: best position found so far.
        - `X_new`: whale's proposed next position; `D` and `D'`: component-wise
          distances from the whale to the best position.
        - `A` and `C`: coefficient vectors; `r₁` and `r₂`: random vectors in
          `[0, 1]`; `a`: parameter decreasing from 2 toward 0.
        - `b`: spiral-shape constant (1); `ℓ`: random spiral value in `[-1, 1]`.
          A random choice selects the spiral behavior or the encircling /
          random-whale behavior.
        """
    )

with gwo_tab:
    st.subheader("Grey Wolf Optimizer")
    st.caption(
        f"2D Sphere run — frame {animation_frame} of "
        f"{ANIMATION_FRAME_COUNT - 1}. Wolves and the alpha, beta, and delta leaders."
    )
    st.image(load_animation_frame(GWO_GIF, animation_frame), width="stretch")
    if st.button("View full animation", key="view-full-gwo"):
        show_full_gwo_animation()
    st.markdown(
        """
        **How GWO works**

        1. Initialize wolves and rank them by fitness. The three best are the
           **alpha**, **beta**, and **delta** leaders.
        2. Each wolf calculates a candidate position relative to each leader.
        3. Move the wolf to the average of those three candidate positions and
           clip it to the search bounds.
        4. Reduce `a` from 2 toward 0 over the iterations to shift from broader
           exploration toward leader-guided exploitation.
        """
    )
    st.latex(
        r"D_\alpha = |C_1X_\alpha-X|,\qquad "
        r"X_1 = X_\alpha-A_1D_\alpha"
    )
    st.latex(
        r"D_\beta = |C_2X_\beta-X|,\qquad "
        r"X_2 = X_\beta-A_2D_\beta"
    )
    st.latex(
        r"D_\delta = |C_3X_\delta-X|,\qquad "
        r"X_3 = X_\delta-A_3D_\delta"
    )
    st.latex(r"X_{\mathrm{new}} = \frac{X_1+X_2+X_3}{3}")
    st.markdown(
        """
        **Symbol legend**

        - `X`: current wolf position; `X_alpha`, `X_beta`, `X_delta`: positions
          of the three best wolves.
        - `X₁`, `X₂`, `X₃`: candidate positions guided by alpha, beta, and
          delta; `X_new`: their average, the wolf's next position.
        - `D_alpha`, `D_beta`, `D_delta`: component-wise distances to each
          leader; `A₁`–`A₃` and `C₁`–`C₃`: coefficient vectors.
        - `r₁`, `r₂`: random vectors in `[0, 1]`; `a`: parameter decreasing
          from 2 toward 0. Coefficients are calculated as `A = 2ar₁ − a`
          and `C = 2r₂`.
        """
    )

with overview_tab:
    st.subheader("Project overview")
    st.markdown(
        """
        - **WOA** models encircling, spiral bubble-net attacking, and random search.
        - **GWO** updates its population using the alpha, beta, and delta leaders.
        - **Benchmarks** include Sphere, Rastrigin, Rosenbrock, and Ackley.
        - **Comparison** reports average and best fitness, standard deviation,
          execution time, convergence, and per-run results.

        The animations are pre-generated 2D visualizations. The benchmark
        comparison can use higher-dimensional search spaces.
        """
    )

with applications_tab:
    st.subheader("Where can these algorithms be useful?")
    st.write(
        "WOA and GWO are population-based, derivative-free optimizers. They can "
        "search bounded parameter spaces when an objective can be evaluated but "
        "is difficult to optimize with gradient-based methods."
    )
    st.info(
        "These are example application areas, not experiments performed by this "
        "project. The current implementation optimizes benchmark functions and "
        "does not include real-world datasets or application-specific constraints."
    )

    woa_applications, gwo_applications = st.columns(2)
    with woa_applications:
        st.markdown(
            """
            **WOA — Whale Optimization Algorithm**

            - **Controller tuning:** search for PID gains that reduce simulated
              tracking error.
            - **Engineering design:** balance continuous design variables such
              as component dimensions, weight, and cost.
            - **Model tuning:** search continuous machine-learning parameters
              when each candidate can be scored by validation performance.

            WOA alternates between moving toward the current best, following a
            spiral around it, and exploring around another whale.
            """
        )
    with gwo_applications:
        st.markdown(
            """
            **GWO — Grey Wolf Optimizer**

            - **Energy-system planning:** tune continuous design or operating
              settings against a simulated cost or efficiency objective.
            - **Parameter estimation:** fit model parameters by minimizing the
              error between predictions and observations.
            - **Engineering optimization:** search bounded continuous variables
              where candidate solutions can be evaluated by a simulator.

            GWO uses its three best candidates (alpha, beta, and delta) to guide
            the rest of the population.
            """
        )

    st.subheader("Important limitations")
    st.markdown(
        """
        - Neither algorithm guarantees the global optimum; results can vary
          between runs.
        - Constraint handling, discrete decisions, and expensive simulations
          may need additional techniques.
        - For a fair application study, compare against suitable baselines and
          report repeated-run quality, variability, and computation time.
        """
    )
