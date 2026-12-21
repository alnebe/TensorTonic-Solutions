def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    return sum([i * j for i, j in zip(x, y)])