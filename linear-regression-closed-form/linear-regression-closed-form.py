import numpy as np

def linear_regression_closed_form(X: list, y: list) -> list:
    """
    Returns the optimal weight vector as a list.
    """
    # Write code here
    # w = A*B
    # A = (xTx)-1 * xTy
    # A = (xTx)-1
    # B = XTy
    X = np.asarray(X)
    y = np.asarray(y)
    X_T = np.transpose(X)
    A = np.linalg.inv(X_T@X)
    B = X_T @ y 
    
    return A @ B
    