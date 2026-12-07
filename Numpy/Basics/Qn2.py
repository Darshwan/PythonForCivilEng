# Sum together every numbers from 0 to 10000 except for those that can be divided by 4 or 7. 
import numpy as np

numbers = np.arange(0, 10001, 1)
print(numbers)
newArr = numbers[(numbers % 4 != 0) * (numbers % 7 != 0)]
print("Boolean Array: ",newArr[:30]) #Prints the First 30 elems of newArr
print(sum(newArr)) #sum of all the elems of newArr