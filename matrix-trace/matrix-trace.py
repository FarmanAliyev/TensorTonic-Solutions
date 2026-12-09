import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    A = np.asarray(A)
    rows, cols = A.shape
    trace = 0
    for elem in range(rows):
        trace += A[elem, elem]
    return trace
