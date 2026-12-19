import numpy as np
from typing import Self

class Matrix(np.ndarray):
    def __new__(cls, A: np.ndarray) -> Self:
        if not cls.validate_matrix(A):
            raise ValueError("Invalid matrix")

        return np.asarray(A).view(cls)

    @staticmethod
    def validate_matrix(A: np.ndarray) -> bool:
        return A.ndim == 2 and A.size > 0 and A.shape[0] == A.shape[1]

    def get_minor(self, rows: tuple[int, ...], cols:tuple[int, ...]) -> Self:
        return self[np.ix_(rows, cols)]

    def get_complementary_minor(self, rows: tuple[int, ...], cols: tuple[int, ...]) -> Self:
        return np.delete(
            np.delete(self, rows, axis=0), cols, axis=1
        )

    def select_rows(self) -> tuple[int, int]:
        zeros = np.sum(self == 0, axis=1)
        return tuple(
            sorted(np.argsort(zeros)[-2:].tolist())
        )
