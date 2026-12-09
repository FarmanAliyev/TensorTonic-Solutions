import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    input = np.asarray(v)
    if input.ndim == 1:
        return np.sqrt(np.sum(input**2))
    else:
        return np.sqrt(np.sum(input**2, axis=1))