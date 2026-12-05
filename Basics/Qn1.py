# Let y = e^-x/10 sin(x). consider 10000 x intervals in the range [0,10]
# 1) Plot the function y vs x in the range [0,10]
# 2) Compute the mean and standard deivation of y for x values in [4,7]
# 3) For x in range [4,7], find the value ym such that 80% of y values are less than ym
# 4) plot dy/dx vs x
# 5) Find the Location where the curve is stationery

#1. Plot the function y vs x in the range [0,10]
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 10001)
y = np.exp(-x/10) * np.sin(x)

plt.figure(figsize=(7.5,4.5))
plt.plot(x, y, linewidth = 1.8, label =r"$y = e^{-x/10}\sin(x)$")

plt.xlabel("x")
plt.ylabel("y")
# plt.show()

#2. Compute the mean and standard deivation of y for x values in [4,7]
a = (x >=4) * (x<=7)
print("MEAN: ",np.mean(y[a]))
print("Standard Deviation: ",np.std(y[a]))

#4. plot dy/dx vs x
dydx = np.gradient(y,x)
plt.plot(x, dydx)
plt.show()

#5. FInd the Stationery Point 

stp = x[1:][dydx[1:] * dydx[:-1] < 0]
print("stationery Point: ",stp)