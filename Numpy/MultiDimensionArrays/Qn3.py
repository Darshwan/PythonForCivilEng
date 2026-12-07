# After examining a circuit full of resistors, you find that the voltage at 4 specified points is given by:
# 3V1 + 2V2 + 3V3 + 10V4 = 4
# 2V1 - 2V2 + 5V3 + 8V4 = 1
# 3V1 + 3V2 + 4V3 + 9V4 = 3
# 3V1 + 4V2 - 3V3 - 7V4 = 2
# FIND ALL THE VOLTAGES

import numpy as np

coffMatrix = np.array([[3,2,3,10],[2,-2,5,8],[3,3,4,9],[3,4,-3,-7]])
consts = np.array([4,1,3,2])
# finding it's solution,
roots = np.linalg.solve(coffMatrix, consts)
print(roots)