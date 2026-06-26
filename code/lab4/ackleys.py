import numpy as np

def ackley(x, a=20, b=0.2, c=2*np.pi):
    x = np.array(x)
    d = len(x)
    
    term1 = -a * np.exp(-b * np.sqrt(np.sum(x**2) / d))
    term2 = -np.exp(np.sum(np.cos(c * x)) / d)
    
    return term1 + term2 + a + np.exp(1)