import numpy as np
from math import sqrt

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    return np.array(
        [
            sum(abs(x) for x in v),
            sqrt(sum(x ** 2 for x in v)),
            max([abs(x) for x in v])
        ]
    )