import numpy as np

def branin_nd(x):
    x = np.asarray(x)
    d = len(x)
    if d < 2: # Handle 1D by padding
        x = np.append(x, 0)
        d = 2
    
    a, b, c, r, s, t = 1.0, 5.1/(4*np.pi**2), 5/np.pi, 6.0, 10.0, 1/(8*np.pi)
    total_score = 0.0
    for i in range(d - 1):
        x1, x2 = x[i], x[i+1]
        term1 = a * (x2 - b * x1**2 + c * x1 - r)**2
        term2 = s * (1 - t) * np.cos(x1)
        total_score += (term1 + term2 + s)
    return total_score

def ackley_nd(x):
    x = np.asarray(x)
    n = len(x)
    a, b, c = 20, 0.2, 2 * np.pi
    sum1 = np.sum(x**2)
    sum2 = np.sum(np.cos(c * x))
    term1 = -a * np.exp(-b * np.sqrt(sum1 / n))
    term2 = -np.exp(sum2 / n)
    return term1 + term2 + a + np.exp(1)