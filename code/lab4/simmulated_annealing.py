import math
import random

def SA(f, x0, T, eps, schedule = 'linear', step = 1):
    """Simulated Annealing optimization algorithm."""
    current = x0
    while True:
        if schedule == 'linear':
            T = T - 0.1 
        elif schedule == 'logarithmic':
            T = T / math.log(1 + step)
        elif schedule == 'exponential':
            gamma = 0.5
            T = T * math.exp(-gamma * step)
        elif schedule == 'fast':
            T = T / (1 + step)
        if T <= 0.1:
            return current
        newc = [current[i] + random.uniform(-eps, eps) for i in range(len(x0))] 
        dE = f(newc) - f(current)

        if dE <= 0:
            current = newc
        else:
            if random.random() < math.exp(-dE / T):
                current = newc

    
    