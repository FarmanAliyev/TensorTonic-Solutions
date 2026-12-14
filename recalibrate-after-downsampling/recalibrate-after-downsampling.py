import numpy as np

def recalibrate_after_downsampling(p: list, negative_keep_rate: float) -> np.ndarray:
    """
    Returns the corrected probabilities for a model trained after keeping only a fraction of the negatives.
    """

    q = []

    for i in p:
        if i == 0 or i == 1:
            q.append(i)
        else:
            q.append(i / (i + (1-i)/negative_keep_rate))

    return q
