import numpy as np
from .matrix import Matrix
from .strategy import DeterminantStrategy

class GaussianDeterminant(DeterminantStrategy):

    def determinant(self, A: Matrix) -> tuple[float, float]:
        if not Matrix.validate_matrix(A):
            raise ValueError("Invalid Matrix")

        matrix = A.astype(float)
        n = A.shape[0]
        sign = 1
        for i in range(n - 1):
            pivot_row = i +  np.argmax(np.abs(matrix[i:, i]))
            if matrix[pivot_row, i] == 0:
                return 0.0, -np.inf
            if pivot_row != i:
                matrix[[pivot_row, i]] = matrix[[i, pivot_row]]
                sign *= -1
            for j in range(i + 1, n):
                factor = matrix[j, i] / matrix[i, i]
                matrix[j, i:] -= factor * matrix[i, i:]

        diagonal = np.diag(matrix)
        if diagonal[-1] == 0:
            return 0.0, -np.inf

        det_sign = sign * np.prod(np.sign(diagonal))
        log_abs_det = np.sum(np.log(np.abs(diagonal)))
        
        return float(det_sign), float(log_abs_det)

