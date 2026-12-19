# Sorter

Sorter benchmarks eight sorting algorithms on the same lists of random integers. A ninth strategy, Stalin Sort, makes for a useful counterexample. It produces an ordered list by dropping values, so it can pass an ordering check while losing most of the input.

![Execution time in milliseconds versus input size for the sorting strategies](./result.png)

**Why do three lines end early?** The runner skips Bubble Sort, Insertion Sort, and Selection Sort above 20,000 elements. The other strategies continue to the last generated size. The chart uses a shared linear scale, so the fastest strategies can be hard to distinguish near the bottom. The results table keeps the individual timings.

## What counts as sorted?

For the input `[4, -2, 4, 1, 7, 3]`, both of these outputs pass the runner’s `Is Sorted` check.

| Strategy | Output | Elements |
|---|---|---:|
| Merge Sort | `[-2, 1, 3, 4, 4, 7]` | 6 |
| Stalin Sort | `[4, 4, 7]` | 3 |

Stalin Sort keeps the first value, then accepts each subsequent value only if it is at least as large as the last one kept. The second 4 survives because equality is allowed. The final 3 disappears because it follows 7.

A full sort also preserves every occurrence of every value. The runner records both input and output lengths, but equal lengths alone cannot prove that all values survived. For integer lists, comparison with Python’s `sorted()` checks both order and contents.

## Running the benchmark

The project requires Python 3.10 or later. The benchmark uses pandas for the results table and Matplotlib for the chart.

### Original package layout

[benchmark.py](./benchmark.py) and [runner.py](./runner.py) use absolute imports. With the project at `Design_Patterns/Second_Midterm_Exam/Strategy/Sorter/`, the following PowerShell commands run from the directory containing `Design_Patterns/`.

```powershell
py -m pip install pandas matplotlib
py -m Design_Patterns.Second_Midterm_Exam.Strategy.Sorter.benchmark
```

### Standalone Sorter folder

A standalone copy needs two local imports because the parent packages are absent.

| File | Original import | Local replacement |
|---|---|---|
| `benchmark.py` | `from Design_Patterns.Second_Midterm_Exam.Strategy.Sorter.runner import Runner` | `from runner import Runner` |
| `runner.py` | `from Design_Patterns.Second_Midterm_Exam.Strategy.Sorter.sorter_strategy import (` | `from sorter_strategy import (` |

The list of imported classes in `runner.py` stays unchanged. With those edits, the commands run inside `Sorter/`.

```powershell
py -m pip install pandas matplotlib
py benchmark.py
```

On macOS and Linux, the equivalent commands use `python3` in place of `py`. The benchmark prints timings, opens the chart, and saves `result.png` in the working directory. This README displays the copy beside it.

## How the benchmark works

The bundled [benchmark script](./benchmark.py) starts with 10,000 integers and increases the input size by 10% per step, up to a limit of 50,000. Each step rounds down to an integer, so the final size can fall short of the limit.

For each size, [Runner](./runner.py) generates one list of random integers from −10,000 through 10,000, inclusive. Every active strategy receives that same list and copies it before sorting. The timer wraps one call to `sort()`, so it includes copying and excludes input generation, validation, and plotting.

Each plotted point represents **one timed call**. The default script sets no random seed. Both the input lists and Quick Sort’s pivot choices can change between runs.

| DataFrame column | Meaning |
|---|---|
| `Size` | Number of input elements |
| `Algorithm` | Strategy name shown in the chart |
| `Time (ms)` | Elapsed time measured with `time.perf_counter()` |
| `Is Sorted` | Whether every adjacent pair is in nondecreasing order |
| `Elements` | Number of output elements |

## A smaller comparison

The following example uses the standalone imports above. It compares three strategies, saves the measurements to CSV, and renders a separate chart without opening a window.

```python
from runner import Runner
from sorter_strategy import CountingSort, MergeSort, QuickSort

runner = Runner([MergeSort(), QuickSort(), CountingSort()])
results = runner.run(start=1000, end=8000, growth_factor=1.0, save_path="timings.csv")

print(results.pivot(index="Size", columns="Algorithm", values="Time (ms)"))
runner.visualize(save_path="comparison.png", show=False)
```

A growth factor of `1.0` doubles the input size at each step, giving 1,000, 2,000, 4,000, and 8,000 elements. A direct call to `Runner().run()` uses different defaults from the bundled script. It starts at 1,000, grows by 50%, and stops before exceeding 10,000.

## Algorithms

The [strategy implementations](./sorter_strategy.py) share a `sort(data)` method and a `name` property. The table gives average running times for the sorting work. Each implementation also makes a linear-size copy of the input.

| Strategy | Average time | Implementation detail |
|---|---:|---|
| Bubble Sort | O(n²) | Stops after a pass with no swaps. |
| Insertion Sort | O(n²) | Shifts larger values right to insert each key. |
| Selection Sort | O(n²) | Scans the remaining suffix for its minimum. |
| Merge Sort | O(n log n) | Merges sorted halves, taking equal values from the left half first. |
| Heap Sort | O(n log n) | Builds a max heap and moves its largest value to the end at each step. |
| Quick Sort | O(n log n) expected | Picks a random pivot. Repeatedly unbalanced partitions can take O(n²) time. |
| Counting Sort | O(n + k) | Offsets counts by the minimum value to handle negative integers. |
| Radix Sort | O(d(n + 10)) | Sorts decimal digits in separate negative and nonnegative groups, then recombines them. |
| Stalin Sort | O(n) | Keeps a nondecreasing subsequence. Its timing measures filtering. |

Here, **n** is the input length, **k** is the integer range `max(data) - min(data) + 1`, and **d** is the number of decimal digits in the largest absolute value. The default generator limits **k** to 20,001 even as **n** grows. That bound matters for Counting Sort because its count array needs one slot per possible integer in the range.

## Adding a strategy

The project uses the Strategy pattern. `Runner` handles input generation, timing, and plotting. Each subclass of `SortStrategy` supplies a unique name and a sorting method that leaves the original input intact.

A baseline using Python’s built-in sort fits the same interface.

```python
from runner import Runner
from sorter_strategy import MergeSort, SortStrategy

class PythonSort(SortStrategy):
    @property
    def name(self) -> str:
        return "Python sorted()"

    def sort(self, data: list[int]) -> list[int]:
        return sorted(data)

runner = Runner([MergeSort(), PythonSort()])
results = runner.run(start=500, end=2000, growth_factor=1.0)
```
