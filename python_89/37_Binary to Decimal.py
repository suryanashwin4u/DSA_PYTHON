# Given a string b representing a binary number, return its decimal equivalent as an integer.

# Examples:

# Input : b = 111
# Output : 7
# Explanation : The decimal equivalent of the binary number 111 is 22 + 21 + 20 = 7.
# Input : b = 1010
# Output : 10
# Explanation : The decimal equivalent of the binary number 1010 is 23 + 21 = 10.
# Input: b = 100001
# Output: 33
# Explanation : The decimal equivalent of the binary number 100001 is 25 + 20 = 33.

# Constraints:
# 1 <= number of bits in binary number  <= 16

# Expected Complexities
# Time Complexity: O(log n)
# Auxiliary Space: O(1)

class Solution:
    def binaryToDecimal(self, b: str) -> int:
        decimal_val = 0
        for char in b:
            # Shift previous bits left (multiply by 2) and add current bit
            decimal_val = decimal_val * 2 + int(char)
        return decimal_val