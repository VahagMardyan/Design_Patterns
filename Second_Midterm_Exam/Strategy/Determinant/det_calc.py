from .matrix import Matrix
from .strategy import DeterminantStrategy

class DeterminantCalculator:
    def __init__(self, strategy: DeterminantStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: DeterminantStrategy) -> None:
        self._strategy = strategy

    def determinant(self, A: Matrix) -> tuple[float, float]:
        return self._strategy.determinant(A)
