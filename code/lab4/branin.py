import numpy as np

def branin_nd(x):
    x = np.asarray(x)
    d = len(x)
    
    if d < 2:
        raise ValueError("Branin function requires at least 2 dimensions.")
    
    # Constants
    a = 1.0
    b = 5.1 / (4 * np.pi**2)
    c = 5 / np.pi
    r = 6.0
    s = 10.0
    t = 1 / (8 * np.pi)
    
    total_score = 0.0
    
    # Generalizing for more than 2 dimensions
    # For a 5D input, this evaluates pairs (x0,x1), (x1,x2), (x2,x3), (x3,x4)
    for i in range(d - 1):
        x1, x2 = x[i], x[i+1]
        
        term1 = a * (x2 - b * x1**2 + c * x1 - r)**2
        term2 = s * (1 - t) * np.cos(x1)
        term3 = s
        
        total_score += (term1 + term2 + term3)
        
    return total_score