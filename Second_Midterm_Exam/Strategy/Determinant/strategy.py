from abc import ABC, abstractmethod
from .matrix import Matrix

class DeterminantStrategy(ABC):
    @abstractmethod
    def determinant(self, A: Matrix) -> tuple[float, float]:
        pass
