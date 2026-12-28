# You need to use lambda expression to calculate square of a given number n.

# Examples :

# Input: n = 5 
# Output: 25
# Input: n = 6
# Output: 36
# Constraints:

# -10^4 ≤ n ≤ 10^4

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)


class Solution:
    def square(self, n: int) -> int:
        sq = lambda x: x * x
        return sq(n)