import numpy as np



def flower(x, a=1.0, b=1.0, c=4.0):
    if len(x) != 2:
        raise ValueError("Input must be a 2-d vector")
    
    x1, x2 = x[0], x[1]
    
    return a * np.sqrt(x1**2 + x2**2) + b * np.sin(c * np.arctan2(x2, x1))


