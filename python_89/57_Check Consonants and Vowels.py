# You are given a string s, containing only lowercase letters. Count the number of vowels and the number of consonants.

# If vowel count > consonant return 1.
# If vowel count < consonant return -1.
# If vowel count = consonant return 0.
# Examples:

# Input: s = thequickbrownfoxjumpsoverthelazydog
# Output: -1
# Explanation: The string contains 11 vowels and 24 consonants. Since the number of consonants is greater than the number of vowels, the output is -1
# Input: s = aaaaaa
# Output: 1
# Explanation: The string contains 6 vowels and 0 consonants. Since the number of consonants is lesser than the number of vowels, the output is 1
# Input: s = abab
# Output: 0
# Explanation: The string contains 2 vowels and 2 consonants. Since the number of consonants is same as than the number of vowels, the output is 0
# Constraints:

# 1 ≤ s.size() ≤ 104
# s consists only of lowercase English alphabets

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(1)

class Solution:
    def checkString(self, s: str) -> int:
        vowels = set("aeiou")
        vowel_count = 0
        consonant_count = 0

        for ch in s:
            if ch in vowels:
                vowel_count += 1
            else:
                # Constraints guarantee s consists only of lowercase English letters
                consonant_count += 1

        if vowel_count > consonant_count:
            return 1
        elif vowel_count < consonant_count:
            return -1
        return 0