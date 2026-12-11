import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """

    # 2nd approach
    coefs = np.asarray(coefficients)
    f_x = 0
    f_x_plus_h = 0
    for i, coef in enumerate(coefs):
        f_x += coef*x**i
        f_x_plus_h += coef*(x+h)**i

    return (f_x, f_x_plus_h, (f_x_plus_h-f_x)/h)
        
