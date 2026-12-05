# The Power Emitted by a BlackBody is P = AσεT⁴.After measuring the temperature of a star you find that T(t) = T₀*1/(1+e^-kt). Plot the total energy emitted by the star as a function of time using the fact that E(t)=P(t') dt' [t'=0,t'=t]
import matplotlib.pyplot as plt
import numpy as np

# P(t) = AσεT(t)⁴ = Aσε(T₀)⁴(1/1+e^-kt)⁴
kt = np.linspace(0, 3, 100)
P = (1/(1+np.exp(-kt)))**4
E = np.cumsum(P) * (kt[1] - kt[0])

plt.plot(kt, E)
plt.grid()
plt.show()