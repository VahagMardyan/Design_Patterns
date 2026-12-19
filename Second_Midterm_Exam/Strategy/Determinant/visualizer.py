import numpy as np
import matplotlib.pyplot as plt


class BenchmarkVisualizer:
    COLORS = {
        "Gaussian": "#EF476F",
        "Vectorized": "#118AB2",
        "NumPy": "#06D6A0",
        "Laplace": "#FFB703"
    }

    def __init__(
        self,
        sizes: list[int],
        timings: dict[str, list[float]]
    ):
        self.sizes = np.array(sizes)
        self.timings = {
            name: np.array(values)
            for name, values in timings.items()
        }

    def plot_execution_time(self, ax):
        for name, times in self.timings.items():
            ax.plot(
                self.sizes,
                times,
                marker="o",
                linewidth=2,
                label=name,
                color=self.COLORS.get(name)
            )

        ax.set_title("Execution Time")
        ax.set_xlabel("Matrix Size (N)")
        ax.set_ylabel("Time (ms)")
        ax.set_ylim(bottom=0)
        ax.legend()
        ax.grid(True, alpha=0.3)

    def plot_logarithmic(self, ax):
        for name, times in self.timings.items():
            ax.plot(
                self.sizes,
                times,
                marker="o",
                linewidth=2,
                label=name,
                color=self.COLORS.get(name)
            )

        ax.set_xscale("log")
        ax.set_yscale("log")

        ax.set_title("Execution Time — Log Scale")
        ax.set_xlabel("Matrix Size (N)")
        ax.set_ylabel("Time (ms)")

        ticks = self.sizes[(self.sizes <= 6) | (self.sizes == 8) | (self.sizes >= 10)]
        ax.set_xticks(ticks, labels=ticks)
        ax.minorticks_off()

        ax.legend()
        ax.grid(True, which="both", alpha=0.3)

    def plot_speedup(self, ax):
        baseline = self.timings["Gaussian"]

        for name, times in self.timings.items():
            speedup = baseline / times

            ax.plot(
                self.sizes,
                speedup,
                marker="o",
                linewidth=2,
                label=name,
                color=self.COLORS.get(name)
            )

        ax.set_xscale("log")
        ax.set_yscale("log")

        ticks = self.sizes[(self.sizes <= 6) | (self.sizes == 8) | (self.sizes >= 10)]
        ax.set_xticks(ticks, labels=ticks)
        ax.minorticks_off()

        ax.set_title("Speedup Relative to Gaussian")
        ax.set_xlabel("Matrix Size (N)")
        ax.set_ylabel("Speedup (×)")

        ax.legend()
        ax.grid(True, which="both", alpha=0.3)

    def plot_bar_chart(self, ax):
        x = np.arange(len(self.sizes))

        count = len(self.timings)
        width = 0.8 / count

        for i, (name, times) in enumerate(self.timings.items()):
            offset = (i - (count - 1) / 2) * width

            valid = np.isfinite(times)
            ax.bar(
                x[valid] + offset,
                times[valid],
                width=width,
                label=name,
                color=self.COLORS.get(name)
            )

        ax.set_yscale("log")
        ax.set_xticks(x)
        ax.set_xticklabels(
            [f"{n}×{n}" for n in self.sizes],
            rotation=50, ha="right", fontsize=9
        )

        ax.set_title("Algorithm Comparison")
        ax.set_xlabel("Matrix Size")
        ax.set_ylabel("Time (ms) — Log Scale")

        ax.legend()
        ax.grid(axis="y", alpha=0.3)

    def show(self, save: bool = False):
        plt.style.use("seaborn-v0_8-whitegrid")

        fig, axes = plt.subplots(
            2, 2,
            figsize=(16, 10),
            layout="constrained"
        )

        fig.suptitle(
            "Determinant Algorithms Benchmark",
            fontsize=20,
            fontweight="bold"
        )

        self.plot_execution_time(axes[0, 0])
        self.plot_logarithmic(axes[0, 1])
        self.plot_speedup(axes[1, 0])
        self.plot_bar_chart(axes[1, 1])

        if save:
            fig.savefig(
                "benchmark_results.png",
                dpi=300,
                bbox_inches="tight"
            )

        plt.show()
