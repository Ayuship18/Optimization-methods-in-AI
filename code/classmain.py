import math
import random

def f(x):
    # assuming x has 2 corrdinates
    return 2*x[0]**2 - math.sin(x[1])


def booth(x):
    # implementing the booth's test function from page 582 of KW textbook
    return (x[0] + 2 *x[1] - 7)**2 + (2*x[0] + x[1] - 5)**2

def hc(f, x0, eps, steps = 1000):
    # stochastic hill climber for continuous functions
    # assuming minimization

    current = x0

    for _ in range(steps):
        newc = [current[i] + random.uniform(-eps, eps) for i in range(len(x0))]
        if f(newc) <= f(current):
            current = newc

    return current

print(hc(booth, [1,1], 0.1, 1000))
