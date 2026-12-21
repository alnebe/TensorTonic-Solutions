import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as v.
    """
    va = np.array(v)
    if va.ndim > 1:
        magnitude = np.sqrt(np.sum(np.pow(va, 2), axis=1))
        magnitude = magnitude.reshape(magnitude.shape[0], 1)
    else:
        magnitude = np.sqrt(np.sum(np.pow(va, 2)))

    return np.divide(va, magnitude, where=magnitude!=0)