# Given a number n, find the first digit of the number.

# Examples:

# Input: n = 123
# Output: 1
# Input: n = 976
# Output: 9
# Constraints:

# 1 ≤ n ≤ 10^9

# Expected Complexities
# Time Complexity: O(log n)
# Auxiliary Space: O(1)

class Solution:
    def firstDigit(self, n: int) -> int:
        while n >= 10:
            n //= 10
        return n