import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    
    x = np.asarray(X, dtype=float)

    # Compute mean
    mean = x.mean(axis=0, keepdims=True)

    # Create centered matrix
    center = x - mean

    # Compute covariance matrix
    cov = center.T @ center / (x.shape[0])

    # Take variances
    vars = np.diag(cov)

    # Find standard deviations
    stds = np.sqrt(vars)

    # Find outer products
    outer_prod = np.outer(stds, stds.T)

    # Find Pearson correlation matrix
    nans = np.full_like(cov, np.nan, dtype=float)
    pearson_corrs = np.divide(cov, outer_prod, out=nans, where= outer_prod != 0)
    
    return pearson_corrs