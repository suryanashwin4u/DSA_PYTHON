# Given two complex numbers c1 and c2, add them and return the resulting complex number.

# A structure (or class) Complex is already defined with the following data members:

# real: stores the real part of the complex number.
# img: stores the imaginary part of the complex number.
# Example :

# Input: c1.real = 3, c1.img = 6, c2.real = -1, c2.img = 4
# Output: 2 + 10i
# Explanation: The real part of the result is 3 + (-1) = 2. The imaginary part of the result is 6 + 4 = 10. Therefore, the resulting complex number is 2 + 10i.
# Constraints:

# -10^9 ≤ c1.real, c1.img, c2.real, c2.img ≤ 10^9

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

'''Structure of a Complex Number'''
class Complex:
    def __init__(self, real=0, img=0):
        self.real = real
        self.img = img

class Solution:
    def add(self, c1, c2):
        # code here
        real_sum = c1.real + c2.real
        img_sum = c1.img + c2.img
        return Complex(real_sum, img_sum)