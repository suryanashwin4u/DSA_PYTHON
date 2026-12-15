# Given two strings s1 and s2, join s1 and s2 into one string, reverse it, and return the reversed string.

# Examples:

# Input: s1 = "Geeks", s2 = "forGeeks"
# Output: "skeeGrofskeeG" 
# Explanation: Joining s1 and s2 to get "GeeksforGeeks" then reversing it to "skeeGrofskeeG".
# Input: s1 = "Practice", s2 = "Geeks"
# Output: "skeeGecitcarP"
# Explanation: Joining s1 and s2 to get "PracticeGeeks" then reversing it to"skeeGecitcarP".
# Constraints:

# 1 ≤ s1.size(), s2.size() ≤ 103
# s1 consists only of English alphabets
# s2 consists only of English alphabets


# Expected Complexities
# Time Complexity: O(|s1| + |s2|)
# Auxiliary Space: O(|s1| + |s2|)

class Solution:
  def concatReverse(self, s1, s2):
    # Join s1 and s2, then slice with step -1 to reverse
    return (s1 + s2)[::-1]