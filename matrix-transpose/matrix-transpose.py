import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A = np.asarray(A)

    N, M = A.shape

    matrix_transpose = np.zeros([M, N], dtype=A.dtype)
    for i in range(M):
        for j in range(N):
            matrix_transpose[i, j] = A[j, i]
    return matrix_transpose
