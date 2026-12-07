def bisectionIteration(f, x1, x2, tol):
    f1, f2 = f(x1), f(x2)
    if f1 == 0:
        return x1, 0
    if f2 == 0:
        return x2, 0
    if f1 * f2 > 0:
        raise ValueError("f(x1) and f(x2) must have opposite signs.")
    
    x0 = x1
    for i in range(0, 10):
        x0 = (x1+x2)/2
        f0 = f(x0)

        if f0 == 0 or (x2-x1)/2 < tol:
            return x0
        if f1 * f0 < 0:
            x2, f2 = x0, f0
        else:
            x1, f1 = x0, f0

    return x0

def f(x):
    return x**3 + x**2 - 1
root = bisectionIteration(f, x1=-1, x2=1, tol=1e-10)
print(f"Root: {root}")

