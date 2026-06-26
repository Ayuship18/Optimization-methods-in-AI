import numpy as np
from scipy.optimize import minimize

def basis(i, n):
    e = np.zeros(n)
    e[i] = 1.0
    return e


def norm(x, y):
    """euclidean distance between two points x and y"""
    return np.linalg.norm(np.array(x) - np.array(y))


def line_search(f, x, d):
    """Performs a  line search to find the optimal step size """

    def phi(alpha):
        return f(x + alpha * d)

    result = minimize(phi, 0.0)  # initial guess alpha = 0
    return result.x[0]



def cyclic_coordinate_search(f, x0, tol=1e-6, max_iter=1000):

    x = np.array(x0, dtype=float)
    n = len(x)
    history = [x.copy()]

    for k in range(max_iter):
        x_old = x.copy()

        # looping over all coordinates 
        for i in range(n):
            d = basis(i, n)
            alpha = line_search(f, x, d)
            x = x + alpha * d

        history.append(x.copy())

        # Stopping criterion
        if norm(x, x_old) < tol:
            print(f"Converged in {k+1} iterations.")
            return x, history

    print("Maximum iterations reached.")
    return x, history