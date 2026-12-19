import math
from collections.abc import Iterator
import itertools as it
from .matrix import Matrix
from .strategy import DeterminantStrategy

class LaplaceDeterminant(DeterminantStrategy):
    @staticmethod
    def generate_combinations(n: int, k: int) -> Iterator[tuple[int, ...]]:
        return it.combinations(range(n), k)

    @staticmethod
    def get_sign(rows: tuple[int, ...], cols: tuple[int, ...]) -> int:
        return (-1) ** (sum(rows) + sum(cols))

    def determinant(self, A: Matrix) -> tuple[float, float]:

        if not Matrix.validate_matrix(A):
            raise ValueError('Invalid Matrix')

        value = self._determinant(A)
        if value == 0:
            return 0.0, -math.inf
        return (1.0 if value > 0 else -1.0), math.log(abs(value))

    def _determinant(self, A: Matrix) -> int | float:
        """Keep signed scalar minors until the entire expansion is complete."""
        n = A.shape[0]

        if n == 1:
            return A[0, 0].item()

        if n == 2: # 2x2 Matrix
            a, b, c, d = A.ravel().tolist()
            return a * d - b * c

        rows = A.select_rows()
        cols = self.generate_combinations(n, len(rows))
        result = 0

        for col_pair in cols:
            minor = self._determinant(A.get_minor(rows, col_pair))
            if minor == 0:
                continue

            complementary_minor = self._determinant(A.get_complementary_minor(rows, col_pair))

            result += self.get_sign(rows, col_pair) * minor * complementary_minor

        return result
