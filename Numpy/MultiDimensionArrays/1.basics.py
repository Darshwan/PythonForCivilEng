import numpy as np
#Creating a Multidimensional Arrays
multiDimensionalArray = np.array([[4,6,4],[1,2,3],[2,5,3]]) #2D array(Matrix)
print("Array: \n", multiDimensionalArray)
# OPERATIONS WORK IN SIMILAR WAY
print(multiDimensionalArray*2) #multiplies each Elements
print(1/multiDimensionalArray) 
#TURN ANY N DIMENSIONAL ARRAY INTO 1D ARRAY USING ravel() method
print("Ravelled Array: ", multiDimensionalArray.ravel())
#Boolean Indexing also works the same way
print(multiDimensionalArray>5) #returns the boolean value of the condition for each elem
#ELEMENT INDEXING 
print(multiDimensionalArray[0]) #Gives the First Row
print(multiDimensionalArray[:,0]) # ":" goes into every rows then takes 0th elem from each of them
print(multiDimensionalArray[1:,:2]) # skips first row then only takes first two elements