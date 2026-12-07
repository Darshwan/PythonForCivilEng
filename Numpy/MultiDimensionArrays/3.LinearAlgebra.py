import numpy as np
# Matrix Operations
matrixA = np.array([[2,4,0], [3,-5,2], [4,-2,9]])
vectorA = np.array([2,4,5])
vectorB = np.array([9,0,4])
print(matrixA.T) # gives the transpose of the matrixA
print(matrixA @ vectorA) # '@' does matrix Multiplication in NUMPY.

# DOT & CROSS PRODUCT OF VECTORS 
print(np.dot(vectorA,vectorB))
print(np.cross(vectorA, vectorB))

# Solution of Systems of Equations
# 3x+2y+z=4
# 5x-5y+4z=3
# 6x+z=0
coffMatrix = np.array([[3,2,1],[5,5,4],[6,0,1]])
constVector = np.array([4,3,0])
# We use method linalg.solve() method to find the solution of systems of equations
roots = np.linalg.solve(coffMatrix, constVector)
print("Roots: ", roots)

# EIGAN VALUES AND EIGAN VECTORS OF A MATRIX 
# For the Eigan values of matrixA
eiganValues, eiganVectors = np.linalg.eigh(matrixA) #returns both values and vectors

# Grabbing the 1st Eigan Vectors only
eiganVectors1 = eiganVectors[:,0]
print("First EiganVectors: ", eiganVectors1)

print(matrixA @ eiganVectors1) # must be equal to,
print(eiganValues[0] * eiganVectors1)