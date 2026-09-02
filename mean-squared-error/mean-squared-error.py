import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    # Write code here
    diff = np.asarray(y_pred) - np.asarray(y_true)
    sum = 0
    for i in diff:
        sum += i**2

    return sum/len(diff)