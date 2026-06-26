import math

# defining the objective function and the first derivative
def f(x):
    return x**2 + 10 * math.sin(x)

def df(x):
    return 2 * x + 10 * math.cos(x)


# secant method 
def secant_method(df, x0, x1, epsilon=1e-6, max_iter=100):
    for k in range(max_iter):
        df_x0 = df(x0)
        df_x1 = df(x1)
        
        # checking for devision by zero 
        if abs(df_x1 - df_x0) < 1e-12:
            break
            
        # the formula of secant function
        x_next = x1 - ((x1 - x0) / (df_x1 - df_x0)) * df_x1
        
        # checking for convergance 
        if abs(x_next - x1) < epsilon:
            return x_next, k
        
        # updating 
        x0, x1 = x1, x_next
        
    return x1, max_iter


if __name__ == "__main__":
    start_pt1 = 1.0
    start_pt2 = 0.0
    
    root, iterations = secant_method(df, start_pt1, start_pt2)
    
    print(f"--- Secant Method Results ---")
    print(f"Initial points: {start_pt1}, {start_pt2}")
    print(f"Minimum found at x ≈ {root:.6f}")
    print(f"f(x) at minimum: {f(root):.6f}")
    print(f"Iterations: {iterations}")