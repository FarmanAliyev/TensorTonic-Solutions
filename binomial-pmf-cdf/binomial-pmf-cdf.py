import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """

    def compute_pmf(n: int, p: float, k: int):
        return p**k * (1 - p)**(n-k) * math.factorial(n) / (math.factorial(k) * math.factorial(n-k))

    pmf = compute_pmf(n, p, k)

    cdf = 0
    for i in range(k+1):

        cdf += compute_pmf(n, p, i)


    return {"pmf": pmf, "cdf": cdf}