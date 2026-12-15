# Given a function utility() which prints count every time it is called. The function will be called by the driver's code n times.

# You just need to declare count variable in its right place in the code.

# Examples:

# Input: n = 4
# Output: 1 2 3 4
# Input: n = 2
# Output: 1 2

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

class Solution:
    cnt = 0

    def utility(self):
        self.cnt += 1
        print(self.cnt, end=' ')
