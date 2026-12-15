import matplotlib.pyplot as plt
import numpy as np


def bisectionIteration(f, x1, x2, tol):
    f1, f2 = f(x1), f(x2)  # Calculate the Functional Value of the approximate points
    if f1 == 0:
        return x1, []
    if f2 == 0:
        return x2, []
    if f1 * f2 > 0:
        raise ValueError("Approximate Functional Values should be of opposite signs.")
    guesses = []  # Store the (iteration, x, y) for plotting
    x0 = x1
    for iteration in range(0, 20):  # Enough steps to reach tol on [1, 2]
        x0 = (x1 + x2) / 2
        f0 = f(x0)
        guesses.append((iteration, x0, f0))
        if f0 == 0 or abs(x2 - x1) / 2 < tol:
            return x0, guesses

        if f1 * f0 > 0:
            x1, f1 = x0, f0
        else:
            x2, f2 = x0, f0

    return x0, guesses


def f(x):
    return np.exp(0.5 * x + 3) + np.cos(0.4 * x) - 50


root, guesses = bisectionIteration(f, x1=1, x2=2, tol=5e-6)
print("Root: ", root)


# Vectorized curve using numpy
xs = np.linspace(0.7, 2.3, 300)
ys = f(xs)

guess_xs = np.array([g[1] for g in guesses])
guess_ys = np.array([g[2] for g in guesses])

# 1. Draw the function and zero line
plt.plot(xs, ys, linewidth=2, label="f(x) = exp(0.5x + 3) + cos(0.4x) - 50")
plt.axhline(0, color="black", linewidth=1)

# 2. Hop path connecting successive midpoint guesses on the curve
plt.plot(guess_xs, guess_ys, linestyle="-", marker="o", color="red", label="Search path")

# 3. Drop-lines and iteration labels
for iteration, x0, f0 in guesses:
    plt.plot([x0, x0], [0, f0], linestyle=":", color="gray")
    plt.text(x0, f0 + 0.04, f"S{iteration}", ha="center", color="red")

# 4. Highlight final guess
plt.axvline(root, color="green", linestyle="--", label=f"Final guess ~ {root:.4f}")

plt.title("Bisection Hop Path: Watching Guesses Converge")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid(True)
plt.show()