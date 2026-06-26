from scipy.optimize import approx_fprime
from scipy.optimize import minimize
import random
import numpy as np 

def booth(x):
    x1, x2 = x
    return (x1 + 2*x2 - 7)**2 + (2*x1 + x2 - 5)**2

def est_grad(x, fx):
    return approx_fprime(x, fx, 1.49e-08)

x0_large = [random.uniform(-100, 100), random.uniform(-100, 100)]
res_large = minimize(booth, x0_large, method='Newton-CG', jac=est_grad)

# trying with smaller initial point
x0_small = [random.uniform(-2, 2), random.uniform(-2, 2)]
res_small = minimize(booth, x0_small, method='Newton-CG', jac=est_grad)

# testing the results
print("Initial point:", x0_large)
print("Optimal point:", res_large.x)
print("Initial point:", x0_small)
print("Optimal point:", res_small.x)