# Given a string s, slice it so that the output is a substring containing the entire string s except the first and last characters.

# Examples:

# Input: s = "Hello"
# Output: ell
# Explanation: The first and last character are ignored.
# Input: s = "World"
# Output: orl
# Explanation: The first and last characters are ignored.
# Constraints:

# 2 ≤ s.size() ≤ 103

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(n)

class Solution:
    def sliceString(self, s):
        return s[1:-1]