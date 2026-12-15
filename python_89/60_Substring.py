# Given a string s and two integers l and r. Print the characters in the range l to r (both inclusive) of the string.
# Note: Assume zero based indexing.

# Examples:

# Input: s = "geeksforgeeks", l = 0 , r = 4
# Output: "geeks" 
# Explanation: Starting from index 0 ('g') to index 4 ('s').
# Input: s = "geeks", l = 2 , r = 4
# Output: "eks"
# Explanation: Starting from index 2 ('e') to index 4 ('s').
# Constraints:

# 1 ≤ s.size() ≤ 105
# 0 ≤ l ≤ r
# r < s.size()
# s consists only of lowercase English alphabets

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(n)

class Solution:
    def substring(self, s: str, l: int, r: int) -> str:
        return s[l : r + 1]

