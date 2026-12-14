# Given two integers a and b, you need to concatenate them so the output is ab and print it.

# Examples:

# Input: a = 5, b = 6
# Output: 56
# Explanation: Concatenate them.
# Input: a = 1, b = 9
# Output: 19
# Explanation: Concatenate them.
# Constraints:

# 0 ≤ a, b ≤ 10^9

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

a = int(input())
b = int(input())

print(str(a) + str(b))