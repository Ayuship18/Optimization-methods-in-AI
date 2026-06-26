import numpy as np
import math


class Momentum:
    
    def __init__(self, alpha, beta):
        self.alpha = alpha
        self.beta = beta
        self.v = None
    
    def init(self, f, grad_f, x):
        self.v = np.zeros_like(x)
        return self
    
    def step(self, f, grad_f, x):
        g = grad_f(x)
        self.v = self.beta * self.v - self.alpha * g
        return x + self.v


# optimizing 
def optimize(method, f, grad_f, x0, max_iter=1000, tol=1e-6):
    
    x = np.array(x0, dtype=float)
    method.init(f, grad_f, x)
    
    for i in range(max_iter):
        
        g = grad_f(x)
        
        if np.linalg.norm(g) < tol:
            break
        
        x = method.step(f, grad_f, x)
    
    return x, f(x), i+1


# univariate test function
def f1(x):
    x = x[0]
    return x**2 + 10*math.sin(x)

def grad_f1(x):
    x = x[0]
    return np.array([2*x + 10*math.cos(x)])


# run optimizer
optimizer = Momentum(alpha=0.01, beta=0.9)

x0 = [5]

xmin, fmin, iters = optimize(optimizer, f1, grad_f1, x0)

print("Univariate result")
print("x =", xmin)
print("f(x) =", fmin)

# Multivariate example


def booth(x):
    x1, x2 = x
    return (x1 + 2*x2 - 7)**2 + (2*x1 + x2 - 5)**2


def grad_booth(x):
    x1, x2 = x

    df_dx1 = 2*(x1 + 2*x2 - 7) + 4*(2*x1 + x2 - 5)
    df_dx2 = 4*(x1 + 2*x2 - 7) + 2*(2*x1 + x2 - 5)

    return np.array([df_dx1, df_dx2])


# run optimizer for multivariate case
x0_multi = [0, 0]

xmin, fmin, iters = optimize(optimizer, booth, grad_booth, x0_multi)

print("\nMultivariate result")
print("x =", xmin)
print("f(x) =", fmin)
