import numpy as np

from time import perf_counter
from statistics import median

from .matrix import Matrix
from .det_calc import DeterminantCalculator
from .strategy import DeterminantStrategy
from .laplace import LaplaceDeterminant
from .gauss import GaussianDeterminant
from .vectorized_gauss import VectorizedGaussianDeterminant
from .numpy_det import NumpyDeterminant
from .visualizer import BenchmarkVisualizer


SEED = 42
LAPLACE_MAX_SIZE = 10
SIZES = [*range(2, 11), 25, 50, 100, 200, 500, 1000]
REPEATS = 5

rng = np.random.default_rng(seed=SEED)


def generate_matrix(n: int) -> Matrix:
    return Matrix(
        rng.integers(-10, 11, size=(n, n))
    )


def measure_time(
    calculator: DeterminantCalculator,
    matrix: Matrix,
    repeats: int = REPEATS
) -> tuple[tuple[float, float], float]:

    if repeats < 1:
        raise ValueError("Repeats must be positive")

    times = []

    # Warm-up
    result = calculator.determinant(matrix)

    for _ in range(repeats):
        start = perf_counter()

        result = calculator.determinant(matrix)

        elapsed = perf_counter() - start
        times.append(elapsed * 1000)

    return result, median(times)


def validate_results(
    results: dict[str, tuple[float, float]]
) -> bool:

    ref_sign, ref_log = results["NumPy"]

    return all(
        sign == ref_sign and
        np.isclose(
            log_det,
            ref_log,
            rtol=1e-9,
            atol=1e-8
        )
        for sign, log_det in results.values()
    )


def benchmark() -> None:
    strategies: dict[str, DeterminantStrategy] = {
        "Laplace": LaplaceDeterminant(),
        "Gaussian": GaussianDeterminant(),
        "Vectorized": VectorizedGaussianDeterminant(),
        "NumPy": NumpyDeterminant()
    }

    calculator = DeterminantCalculator(
        strategies["Gaussian"]
    )

    all_timings: dict[str, list[float]] = {
        name: [] for name in strategies
    }

    header = (
        f"{'Size':<12}"
        + "".join(
            f"{name + ' (ms)':>18}"
            for name in strategies
        )
        + f"{'Correct':>12}"
    )

    print("=" * len(header))
    print(header)
    print("=" * len(header))

    for n in SIZES:
        matrix = generate_matrix(n)

        results = {}
        timings = {}

        for name, strategy in strategies.items():
            if isinstance(strategy, LaplaceDeterminant) and n > LAPLACE_MAX_SIZE:
                all_timings[name].append(np.nan)
                continue

            calculator.set_strategy(strategy)

            result, elapsed = measure_time(
                calculator,
                matrix
            )

            results[name] = result
            timings[name] = elapsed

            all_timings[name].append(elapsed)

        correct = validate_results(results)

        size = f"{n}x{n}"

        print(
            f"{size:<12}"
            + "".join(
                f"{timings[name]:>18.6f}" if name in timings else f"{'--':>18}"
                for name in strategies
            )
            + f"{'OK' if correct else 'FAIL':>12}"
        )

        if not correct:
            print(f"Results: {results}")

    print("=" * len(header))

    visualizer = BenchmarkVisualizer(
        sizes=SIZES,
        timings=all_timings
    )

    visualizer.show(save=True)


if __name__ == "__main__":
    benchmark()
