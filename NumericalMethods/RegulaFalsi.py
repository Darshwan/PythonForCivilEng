def regula_falsi(f, a, b, tol=1e-6):
    """Finding a root of f(x) = 0 in [a, b] using the Regula Falsi method."""
    if f(a) * f(b) >= 0:
        raise ValueError("f(a) and f(b) must have opposite signs.")

    for i in range(0, 8): # Initiates up to 8 iterations
        # Weknow the False position formula
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        fc = f(c)

        # close the function as it goes closest to root
        if abs(fc) < tol:
            return c, i

        # Update the bracket while keeping opposite signs
        if f(a) * fc < 0:
            b = c
        else:
            a = c

    return c

# Example: root of x**3 - x - 2 on [1,2]
if __name__ == "__main__":
    func = lambda x: x**3 - x - 2
    root = regula_falsi(func, a=1, b=2)

    print("Root: ", root)   