# Implement a class ComplexNumber that should

# Define a constructor to initialize the real and imaginary parts
# Overload the + operator to add two ComplexNumber objects.
# The sum of two complex numbers (a + bi) and (c + di) is (a + c) + (b + d)i.

# Note: The driver code handles input reading, object creation, addition, and printing the result.

# Examples:

# Input: real1 = 3, imaginary1 = 2, real2 = 1, imaginary2 = 7
# Output: 4 + 9i
# Explanation: (3 + 2i) + (1 + 7i) = (3 + 1) + (2 + 7)i = 4 + 9i.
# Input: real1 = 10, imaginary1 = 20, real2 = -5, imaginary2 = -8
# Output: 5 + 12i
# Explanation: (10 + 20i) + (-5 + (-8)i) = (10 - 5) + (20 - 8)i = 5 + 12i.
# Constraints:

# 1 ≤ real1, imaginary1, real2, imaginary2 ≤ 50

class ComplexNumber:
    def __init__(self, r, i):
        self.real = r
        self.imaginary = i

    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)