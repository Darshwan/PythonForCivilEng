# Imagine a Rectangular floor panel or steel plate clamped along its four edges while someone stands or places a weight near the middle. Plot the deflection in that floor
import matplotlib.pyplot as plt
import numpy as np

L = 1.0
w_max = 5.0

# Creating 200 evenly spaced sample positions along the horizontal x axis and 200 along the vertical y axis.
x = np.linspace(-L, L, 100) 
y = np.linspace(-L, L, 100)

# Stretching those two 1D lists into matching 200 × 200 coordinate sheets so every (row, col) knows its exact x and y position on the plate.
xv, yv = np.meshgrid(x,y)

# Evaluating the deflection formula spot-by-spot across every cell at once
w = w_max * (1-xv**2/L) * (1-yv**2/L)

plt.contourf(xv, yv, w, levels = 100)
plt.colorbar(label="Deflection w (mm)")
plt.xlabel("x position (m)")
plt.ylabel("y position (m)")
plt.title("Clamped Plate Deflection")
plt.show()