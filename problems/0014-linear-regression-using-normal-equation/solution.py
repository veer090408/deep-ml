import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    X = np.array(X)
    y = np.array(y)
    x_trans = X.T
    theta = np.linalg.inv(x_trans@X)@x_trans@y
    # Your code here, make sure to round
    return np.round(theta,4).tolist()