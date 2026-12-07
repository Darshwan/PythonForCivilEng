import math

def bisectionIteration(f, x1, x2, tol):
    f1, f2 = f(x1), f(x2) # Calculate the Functional Value of the approximate points
    if f1 == 0:
        return f1, 0
    if f2 == 0:
        return f2, 0
    if f1 * f2 > 0:
        raise ValueError("Approximate Functional Values should be of opposite signs.")

    x0 = x1
    for iteration in range(0,5): # 5 iterations
        x0 = (x1+x2)/2
        f0 = f(x0)

        if f0 == 0 or f0 < tol:
            return x0

        if f1 * f0 > 0:
            x2, f2 = x0, f0
        else:
            x1, f1 = x0, f0

    return x0

def f(x):
    return 3*x + math.sin(x) - math.exp(x)

root = bisectionIteration(f, x1=0, x2=1, tol=5e-6)
print("Root: ", root)
