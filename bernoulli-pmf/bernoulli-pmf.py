import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """

    # # pmf
    # px = [p if i==1 else 1-p for i in x]

    # # mean
    # u = p

    # # variance
    # varr = p*(1-p)

    # return {"pmf": np.asarray(px), "mean": u, "variance": varr}

    # 2nd approach

    px = np.asarray(x, dtype=float)

    # masks
    mask_0 = px==0
    mask_1 = px==1

    # pmf
    px[mask_0] = 1-p
    px[mask_1] = p

    # mean
    u = p

    # variance
    varr = p*(1-p)

    return {"pmf": px, "mean": u, "variance": varr}



    