import numpy as np
from .matrix import Matrix
from .strategy import DeterminantStrategy

class NumpyDeterminant(DeterminantStrategy):
    def determinant(self, A: Matrix) -> tuple[float, float]:

        if not Matrix.validate_matrix(A):
            raise ValueError("Invalid Matrix")

        sign, log_abs_det = np.linalg.slogdet(A)
        return float(sign), float(log_abs_det)
    