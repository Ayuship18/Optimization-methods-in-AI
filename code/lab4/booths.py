def booth(x):

    if len(x) != 2:
        raise ValueError("Input must be a 2-dimensional vector.")
    
    x1, x2 = x[0], x[1]
    return (x1 + 2*x2 - 7)**2 + (2*x1 + x2 - 5)**2