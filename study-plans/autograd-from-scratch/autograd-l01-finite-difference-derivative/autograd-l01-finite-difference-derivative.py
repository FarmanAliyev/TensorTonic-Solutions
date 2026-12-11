import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """

    coefs = np.asarray(coefficients, dtype=float)
    powers = np.arange(coefs.shape[0])

    f_x = float(np.sum(coefs*(x**(powers))))
    f_x_plus_h = float(np.sum(coefs*((x+h)**(powers))))
    forward_difference_slope = (f_x_plus_h - f_x) / h

    return (f_x, f_x_plus_h, forward_difference_slope)
