# Consider a Flower Petal r(θ) = 1 + 3Sin(3θ)/4 for  0 ≤ θ ≤ 2π
#1. Make a plot of the flower(find x and y points)
#2. compute the Area using the Calculus Formulae A = ∫ ½ r² dθ [0,2π]
#3. Compute the ArcLength using calculus formulae L = ∫ √r²+(dr/dθ)² dθ [0,2π]

import matplotlib.pyplot as plt
import numpy as np

#1. plot of the flower
theta = np.linspace(0, 2*np.pi, 1000)
r = 1 + 3*np.sin(3*theta)/4
x = r*np.cos(theta)
y = r*np.sin(theta)

plt.figure(figsize=(7.5, 4.5))
plt.plot(x, y, linewidth=1.8, label="plot of the flower Petal r(θ) = 1 + 3Sin(3θ)/4")

plt.xlabel('θ')
plt.ylabel('r(θ) = 1 + 3Sin(3θ)/4')
plt.show()

#2. Compute the Area using the Calculus Formulae A = ∫ ½ r² dθ [0,2π]
Area = 1/2 * sum(r**2) * (theta[1]-theta[0])
print("Area of the petal: ", Area)

#3. Compute the ArcLength ysing calculus formulae L = ∫ √r²+(dr/dθ)² dθ [0,2π]
L = sum(np.sqrt(r**2 + np.gradient(r,theta)**2)) * (theta[1]-theta[0])
print("ArcLength of the petal: ", L)