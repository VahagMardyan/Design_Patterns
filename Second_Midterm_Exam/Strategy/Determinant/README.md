# Determinant

This project began as an exploration of Laplace expansion along two rows. It grew into a benchmark comparing the two-row method, two Python implementations of Gaussian elimination, and NumPy’s `slogdet`.

In one benchmark run, **Laplace expansion took 4.71 seconds for a 10 × 10 matrix**. The row-by-row Gaussian implementation took **3.39 seconds for a 1,000 × 1,000 matrix**.

[Running the benchmark](#running-the-benchmark) · [Timing table](#timing-table) · [Formulas](#how-the-calculations-work) · [Python example](#python-example)

![Four plots comparing execution time, log-scale time, speedup over row-by-row Gaussian elimination, and timings by matrix size. The Laplace series stops at 10 × 10.](./result.png)

The top-right plot uses logarithmic scales on both axes to keep the timings for small matrices visible alongside the larger ones. In the bottom-left plot, the horizontal line at 1× represents row-by-row Gaussian elimination. Points above it are faster.

## Running the benchmark

The project requires Python 3.11 or later. The following PowerShell commands install the dependencies and run the benchmark from the directory containing the `Determinant/` package.

```powershell
py -m pip install numpy matplotlib
py -m Determinant.benchmark
```

On macOS and Linux, the equivalent commands use `python3` in place of `py`. The `-m` flag preserves the package context required for relative imports. The benchmark prints the timings, saves `benchmark_results.png` in the current directory, and opens the plots in Matplotlib.

## Timing table

Each time is the **median of five runs in milliseconds** after one untimed warm-up. The benchmark ran on Windows 11 with Python 3.13.14, NumPy 2.5.4, and OpenBLAS. Timings depend on the hardware, system load, and BLAS thread settings.


| Matrix     | Laplace (ms) | Gaussian (ms) | Vectorized (ms) | NumPy (ms) | Check |
| :----------- | -------------: | --------------: | ----------------: | -----------: | :-----: |
| 2×2       |     0.003700 |      0.055900 |        0.057100 |   0.016900 |  OK  |
| 3×3       |     0.590800 |      0.205800 |        0.204900 |   0.028300 |  OK  |
| 4×4       |     0.337000 |      0.208500 |        0.394900 |   0.029100 |  OK  |
| 5×5       |     4.648300 |      0.341800 |        0.311100 |   0.026700 |  OK  |
| 6×6       |    11.034300 |      0.140300 |        0.116000 |   0.008400 |  OK  |
| 7×7       |    44.168100 |      0.172500 |        0.125600 |   0.008700 |  OK  |
| 8×8       |   103.281800 |      0.212900 |        0.256900 |   0.009000 |  OK  |
| 9×9       |   993.523600 |      0.300900 |        0.196800 |   0.009800 |  OK  |
| 10×10     |  4344.013400 |      0.492900 |        0.621200 |   0.009900 |  OK  |
| 25×25     |           — |      1.671700 |        0.509900 |   0.015300 |  OK  |
| 50×50     |           — |      6.194500 |        3.463100 |   0.042000 |  OK  |
| 100×100   |           — |     37.589200 |        3.005700 |   0.090500 |  OK  |
| 200×200   |           — |    124.471300 |       10.567500 |   2.086500 |  OK  |
| 500×500   |           — |    698.936800 |      191.091700 |  19.769900 |  OK  |
| 1000×1000 |           — |   3209.039700 |     1853.642400 |  47.290400 |  OK  |

A dash means the benchmark skipped Laplace expansion. **OK** means every method that ran returned the same sign as NumPy and a log magnitude within the configured tolerances (`rtol=1e-9`, `atol=1e-8`).

The benchmark generates one matrix per size using `np.random.default_rng(42)` and integers from −10 through 10, inclusive. All methods at a given size receive the same matrix. The five runs capture timing variation for that input. Performance may vary across matrices of the same size.

The biggest gain from vectorization came at 200 × 200, where the vectorized implementation outperformed the row-by-row version by a factor of **11.28**. At 1,000 × 1,000 the gain fell to **1.66×**. The vectorized version creates a temporary array for the entire block it updates at each step. That makes memory traffic worth investigating, though these timings alone can't establish the cause.

## What the four methods do


| Implementation                                | How it computes the result                                                                                                                                             |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Laplace](Determinant/laplace.py)             | Picks the two rows with the most zeros and tries every pair of columns. If the selected 2 × 2 minor is zero, it skips the recursive call for the complementary minor. |
| [Gaussian](Determinant/gauss.py)              | Uses partial pivoting, tracks row swaps, and eliminates one row at a time.                                                                                             |
| [Vectorized](Determinant/vectorized_gauss.py) | Uses the same pivot rule and updates all rows below the pivot in one NumPy broadcasting operation.                                                                     |
| [NumPy](Determinant/numpy_det.py)             | Calls `np.linalg.slogdet`, which uses LAPACK's LU factorization. This is the reference for the checks.                                                                 |

## How the calculations work

The formulas use zero-based indices to match the Python code. The [Python example](#python-example) uses the same matrix.

$$
A = \begin{pmatrix}
2 & 0 & 3 & 1 \\
1 & 3 & -1 & 2 \\
0 & 0 & 2 & -1 \\
3 & -2 & 1 & 4
\end{pmatrix}

$$

### Laplace expansion along two rows

The algorithm fixes two rows $I = \{r,s\}$ with $r < s$. For each pair of columns $J = \{p,q\}$ with $p < q$, it forms a submatrix from the entries at the intersections. The determinant of this submatrix is the selected minor. The complementary minor uses the remaining rows and columns, kept in their original order.

$$
\det A = \sum_{0 \le p < q < n}
(-1)^{r+s+p+q}\,\det(A_{I,J})\,\det(A_{I^c,J^c})

$$

The recursion stops at a single entry or a two-by-two determinant.

$$
\det([a])=a,\qquad
\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc

$$

In this example, the code selects rows 0 and 2. Column 1 contains zeros in both rows, so any pair containing that column contributes zero. For columns 0 and 2, the first surviving term is

$$
(-1)^{0+2+0+2}
\begin{vmatrix}2&3\\0&2\end{vmatrix}
\begin{vmatrix}3&2\\-2&4\end{vmatrix}
= (+1)(4)(16)=64.

$$

The other two pairs are columns 0 and 3, then 2 and 3. Adding all three terms gives

$$
\det A = 64 + (-1)(-2)(1) + (-1)(-5)(-11) = 11.

$$

### Gaussian elimination with partial pivoting

At step $k$, the algorithm selects the row with the largest absolute entry in column $k$ among the rows still being processed.

$$
p = \underset{k \le i < n}{\operatorname{argmax}}\; |a_{ik}|

$$

If that entry is zero, the determinant is zero. Otherwise, the algorithm swaps rows $p$ and $k$ if their indices differ. It then zeros out the entries below the pivot in column $k$.

$$
m_{ik}=\frac{a_{ik}}{a_{kk}},\qquad
R_i \leftarrow R_i-m_{ik}R_k,\qquad i>k

$$

In the first column of the example matrix, the pivot is 3. Swapping rows 0 and 3 puts it at the top. The row that starts with 2 now has index 3, so its update is

$$
R_3 \leftarrow (2,0,3,1)-\frac{2}{3}(3,-2,1,4)
=\left(0,\frac{4}{3},\frac{7}{3},-\frac{5}{3}\right).

$$

Each swap reverses the determinant's sign. After $s$ swaps, the diagonal of the upper triangular matrix $U$ gives

$$
\det A=(-1)^s\prod_{k=0}^{n-1}u_{kk}.

$$

For a nonzero determinant, both Gaussian implementations compute the sign and log magnitude directly to avoid overflowing that product.

$$
\operatorname{sign}(\det A)=(-1)^s\prod_{k=0}^{n-1}\operatorname{sign}(u_{kk}),
\qquad
\ln|\det A|=\sum_{k=0}^{n-1}\ln|u_{kk}|.

$$

### Vectorized Gaussian elimination

After the pivot swap, the remaining block consists of the pivot $a_{kk}$, the rest of its row $r^T$, the column below it $c$, and the trailing block $B$. The column vector $f$ holds the elimination factors.

$$
\begin{pmatrix}a_{kk}&r^T\\c&B\end{pmatrix}
\longrightarrow
\begin{pmatrix}a_{kk}&r^T\\0&B-fr^T\end{pmatrix},
\qquad f=\frac{c}{a_{kk}}.

$$

For the first step above, $f=(1/3,0,2/3)^T$. The code includes the pivot column in the update, so the outer product it subtracts is

$$
\begin{pmatrix}1/3\\0\\2/3\end{pmatrix}
\begin{pmatrix}3&-2&1&4\end{pmatrix}.

$$

The last row of that product is exactly what the row-by-row version subtracts from row 3. Broadcasting applies all three updates at once.

```python
factors = matrix[i + 1:, i] / matrix[i, i]
matrix[i + 1:, i:] -= factors[:, np.newaxis] * matrix[i, i:]
```

## Python example

The calculator accepts any of the four strategies. The example switches from Laplace expansion to vectorized Gaussian elimination and checks that both methods agree on the same matrix.

```python
import math
import numpy as np

from Determinant import Matrix, LaplaceDeterminant
from Determinant.det_calc import DeterminantCalculator
from Determinant.vectorized_gauss import VectorizedGaussianDeterminant

matrix = Matrix(np.array([
    [2, 0,  3,  1],
    [1, 3, -1,  2],
    [0, 0,  2, -1],
    [3, -2, 1,  4],
]))

calculator = DeterminantCalculator(LaplaceDeterminant())
sign, log_abs_det = calculator.determinant(matrix)
print(round(sign * math.exp(log_abs_det)))  # 11

calculator.set_strategy(VectorizedGaussianDeterminant())
other_sign, other_log = calculator.determinant(matrix)
assert sign == other_sign and math.isclose(log_abs_det, other_log)
```

### Why the calculator returns two numbers

`determinant()` returns `(sign, log_abs_det)`, where the second value is the natural logarithm of the determinant's absolute value. A zero determinant is represented by `(0.0, -inf)`.

Multiplying hundreds of diagonal entries can overflow even when each entry is modest. The Gaussian implementations sum their log magnitudes instead. Laplace expansion computes the scalar determinant first and converts it at the end. For large matrices, converting the pair back to a single number with `exp` can cause overflow again.

The constants in [benchmark.py](Determinant/benchmark.py) control the matrix sizes, repeat count, random seed, and Laplace cutoff. The cutoff applies only to the benchmark. Calling the Laplace strategy directly on a large dense matrix can take a very long time.
