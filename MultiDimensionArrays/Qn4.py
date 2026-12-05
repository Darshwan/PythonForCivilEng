# A steel I-beam of span L = 6m carries a triangular distributed load w(x) = w₀x/L from left support (x = 0) to right support (x = L), with w₀ = 24kN/m and flexural rigidity EI = 1.8*10^4kNm².
# Task 1 : compute shear force V(x) and bending moment M(x) across the span using vectorized expressions. Find the location x_max and magnitude of maximum bending moment M_max with np.argmax and np.max.
# Task 2 : Extract all stations where |M(x)| exceeds 75% of M_max and compute what fraction of the beam span lies in that high-moment zone.

# NOTE: HERE THE SAGGING MOMENT IS ASSUMED POSITIVE WHILE PLOTTING

import matplotlib.pyplot as plt 
import numpy as np

L = 6
w_0 = 24
EI = 1.8e4

x = np.linspace(0,L,500)
w = (w_0/L)*x
# FROM THE METHOD OF SECTION
V = 24 - 2 * x**2 # computes Shear Force Across the Beam span
M = 24*x - (2*x**3)/3 # computes Bending Moment across the Beam Span

# 1. Plot of SF and BM along with max BM and it's location.
# index of Maximum value from the NumPy array M gives the M_max using np.argmax() method
x_max = x[np.argmax(M)] # matching position along the beam
M_max = M[np.argmax(M)] # Largest Bending Moment Value
print("Location of Maximum Bending Moment: ", x_max, "m from left")
print("Maximum Bending Moment: ", M_max, "KNm")

# Plotting of Shear Force
plt.figure()
plt.plot(x, V)
plt.title("Shear Force V(x)")
plt.xlabel("x (m)")
plt.ylabel("V (kN)")
plt.grid(True)
plt.show()

# Bending Moment plot and mark maximum point
plt.figure()
plt.plot(x, M)
plt.plot(x_max, M_max, "ro")
plt.title("Bending Moment M(x)")
plt.xlabel("x (m)")
plt.ylabel("M (kN*m)")
plt.grid(True)
plt.show()

# 2. Extract all stations where |M(x)| exceeds 75% of M_max and compute what fraction of the beam span lies in that high-moment zone.
threshold = 0.75 * M_max

# creating a mask where |M(x)| > 0.75 * M_max
high_mask = np.abs(M) > threshold # Compares every element of |M| against threshold and produces an array of True and False values of the exact same length as x.

# Extract the stations (x values) and moments in that zone
x_high = x[high_mask]
M_high = M[high_mask]

# Compute the fraction of the beam span in this zone
span_length_high = x_high[-1] - x_high[0] # Find the first and last stations in that continuous zone so x_high[-1] - x_high[0] gives the physical length of the high-moment segment
span_fraction = span_length_high / L

#plot 
plt.figure()
plt.plot(x, M, label="M(x)")
plt.plot(x_high, M_high, "r-", linewidth=3, label="|M(x)| > 75% M_max")
plt.axhline(threshold, color="gray", linestyle="--", label="75% threshold")
plt.xlabel("x (m)")
plt.ylabel("M (kN*m)")
plt.title("High Bending Moment Zone")
plt.legend()
plt.grid(True)
plt.show()