# Given a string s, check whether it is a valid password. A valid password must contain at least one lowercase character (a-z), one uppercase character (A-Z), one digit (0-9) and one special character from $, # and @.

# Return true if the string satisfies all the conditions; otherwise, return false.

# Examples:

# Input: s = XSeD2h@BC
# Output: true
# Explanation: The string contains uppercase characters, lowercase characters, a digit (2) and a special character (@).
# Input: s = XSeD2hBC
# Output: false
# Explanation: : The string does not contain any special character from $, # or @.
# Constraints:

# 1 ≤ s.size() ≤ 10^5

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(1)

import re


class Solution:

    def isValidPassword(self, s: str) -> bool:
        pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[$#@]).+$"
        return bool(re.search(pattern, s))