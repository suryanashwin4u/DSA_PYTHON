# Given two integers a and b, print 1 if a is greater than b; otherwise, print 0.

# Example :

# Input: a = 4, b = 6
# Output: 0
# Explanation: Since 4 is smaller than 6, the output is 0.
# Input: a = 2, b = -9
# Output: 1
# Explanation: Since 2 is greater than -9, the output is 1.
# Input: a = 5, b = 5
# Output: 0
# Explanation: Since both numbers are equal, a is not greater than b.
# Constraints:

# -1000 ≤ a, b ≤ 1000

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

a = int(input())
b = int(input())

# code here
print(1 if a > b else 0)