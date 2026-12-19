import numpy as np
import math

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """

    # # Convert list to numpy array for fast computations
    # x = np.asarray(x, dtype=float)

    # # Compute mean
    # u = x.mean()

    # # Number of list elements
    # n = x.shape[0]
    
    # # Compute variance using formula
    # varr = np.sum((x - u)**2) / (n - 1)

    # # Compute standard deviation
    # std = np.sqrt(varr)

    # return {"variance": float(varr), "standard_deviation": float(std)}


    # 2nd version

    # number of elements in list
    n = len(x)

    # compute mean
    mean = 0
    for i in x:
        mean += i

    mean = mean / n

    # compute variance
    varr = 0
    for i in x:
        varr += (i - mean)**2

    varr = varr / (n - 1)

    # compute standard deviation
    std = math.sqrt(varr)

    return {"variance": varr, "standard_deviation": std}
        
        
