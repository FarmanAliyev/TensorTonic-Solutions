import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """

    # Convert list to numpy array for fast computations
    x = np.asarray(x, dtype=float)

    # Compute mean
    u = x.mean()

    # Number of list elements
    n = x.shape[0]
    
    # Compute variance using formula
    varr = np.sum((x - u)**2) / (n - 1)

    # Compute standard deviation
    std = np.sqrt(varr)

    return {"variance": float(varr), "standard_deviation": float(std)}
