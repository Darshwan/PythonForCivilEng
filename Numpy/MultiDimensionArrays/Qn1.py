# Let f(x, y) = e^-(x²+y²) * sin(x) for -2≤x≤2 and -2≤y≤2
# 1. Make a contour Plot of f
# 2. Find the Volume |f(x,y)| in the specified x and y range 
# 3. Find the Volume |f(x,y)} in the region where √(x²+y²) > 0.5

import matplotlib.pyplot as plt
import numpy as np

# 1. Contour Plot of f 
x = np.linspace(-2, 2, 1000)
y = np.linspace(-2, 2, 1000)

xv, yv = np.meshgrid(x, y)
f = np.exp(-(xv**2+yv**2)) * np.sin(xv)
plt.contourf(xv, yv, f, levels=50)
plt.colorbar()
plt.show()

# 2.Volume of |f(x,y)| in the specified x and y range 
dx = np.diff(x)[0]
dy = np.diff(y)[0]
volume = np.abs(f.ravel()).sum() * dx * dy
print("Absolute Volume: ", volume)

# Volume |f(x,y)} in the region where √(x²+y²) > 0.5
print(xv**2 + yv**2 > 0.5**2) # gives the array of true and false
# We can use this to index f and it only gives the f at these points
points = f[xv**2 + yv**2 > 0.5**2]
newVolume = np.abs(points.ravel()).sum() * dx * dy
print("Volume in the region where √(x²+y²) > 0.5 is: ", newVolume)