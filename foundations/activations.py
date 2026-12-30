import numpy as np
from numpy.typing import NDArray


class Solution:
    
    def sigmoid(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        ans = []
        for x in z:
            ans.append(round(1/(1+np.exp(-x)), 5))
        return ans

    def relu(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        ans = []
        for x in z:
            if x < 0:
                ans.append(0.0)
            else:
                ans.append(x)
        return ans
