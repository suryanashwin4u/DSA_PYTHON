# Given a character ch representing an English alphabet, determine whether it is a vowel or not.

# Examples:

# Input: ch = 'a'
# Output: true
# Explanation: 'a' is a vowel.
# Input: ch = 'Z'
# Output: false
# Explanation: 'Z' is not a vowel.
# Constraints:

# ch is an English alphabet

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

class Solution:

  def isVowel(self, ch: str) -> bool:
    return ch.lower() in {"a", "e", "i", "o", "u"}