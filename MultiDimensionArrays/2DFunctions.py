import matplotlib.pyplot as plt
import numpy as np
# For Creating a 2D Function in numpy, meshgrid() method is used. and it works as, 
# X (the left-right): copies respective elem into every row so every column knows its x value for the new 2d funtion.
# Y (the up-down): copies first elem across the whole top row and 2nd elem across the whole bottom row so every row knows its y value for new 2d Function
# Altogether the copied elem in every coordinate perform the operation told by 2d funtion and a new value for each coordinate is evaluated.
# This Operation can also be done/solved as nested Loops, 
# for each y_val in y:          # picks the row (0th elem, then 1st elem)
    # for each x_val in x:      # picks the column (0th elem, then 1st elem)
        # compute x_val + y_val and store it in the grid
# But for 1,000 × 1,000 = 1,000,000 spots grid PYTHON is too slow
# np.meshgrid lets you build the full X and Y grids upfront so NumPy can run the math across all squares at once in fast C-backed array code instead of nested Python loops.
x = np.linspace(0, 1, 10)
y = np.linspace(0, 1, 10)
xv, yv = np.meshgrid(x, y)
zv = xv**2 + y**2

# Additionally Color Plot can be done using contourf() method
plt.contourf(xv, yv, zv, levels=1000)
plt.colorbar()
plt.show()