import math
import random
import numpy as np
from objective_func import ackley_nd, branin_nd

def SA_refined(f, x0, T, eps, max_iter, schedule='fast'):
    """Modified SA to add different cooling methods"""
    current = list(x0)
    best_val = f(current)
    
    for step in range(1, max_iter + 1):
        # Temperature Schedules
        if schedule == 'linear':
            T = max(0.01, T - (T / max_iter)) 
        elif schedule == 'logarithmic':
            T = T / math.log(1 + step)
        elif schedule == 'exponential':
            gamma = 0.5
            T = T * math.exp(-gamma * step)
        elif schedule == 'fast':
            T = T / (1 + step)
        
        if T <= 0.001: break

        
        newc = [current[i] + random.uniform(-eps, eps) for i in range(len(x0))]
        val_new = f(newc)
        dE = val_new - f(current)

        if dE <= 0 or random.random() < math.exp(-dE / T):
            current = newc
            if val_new < best_val:
                best_val = val_new
                
    return best_val

# --- Experiment Setup ---
dimensions = [1, 2, 5, 10]
test_functions = {
    "Branin": branin_nd,
    "Ackley": ackley_nd
}
ITERATIONS = 5000 

print(f"{'Function':<10} | {'Dim':<5} | {'Best Value Found':<15}")
print("-" * 35)

for name, func in test_functions.items():
    for d in dimensions:
        # Initial guess: random values between -5 and 5
        x0 = [random.uniform(-5, 5) for _ in range(d)]
        
        # Run SA
        result = SA_refined(func, x0, T=100.0, eps=0.5, max_iter=ITERATIONS)
        
        print(f"{name:<10} | {d:<5} | {result:.6f}")

