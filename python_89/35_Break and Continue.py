# Given an integer n, generate and return a list of numbers from 1 to n according to the following rules:

# Skip any number divisible by 3.
# Stop the iteration when a number divisible by 7 is encountered.
# Include all other numbers in the result.
# Examples:

# Input: n = 15
# Output: [1, 2, 4, 5]
# Explanation:
# 3 is skipped because it is divisible by 3 (continue).
# 6 is skipped for the same reason.
# When 7 is encountered, the loop terminates (break).
# Input: n = 20
# Output: [1, 2, 4, 5]
# Explanation:
# 3 is skipped because it is divisible by 3 (continue).
# 6 is skipped for the same reason.
# When 7 is encountered, the loop terminates (break).
# Constraints:

# 1 ≤ n ≤ 105

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

class Solution:
    def printNumbers(self, n: int) -> list[int]:
        result = []
        for num in range(1, n + 1):
            if num % 7 == 0:
                break
            if num % 3 == 0:
                continue
            result.append(num)
        return result