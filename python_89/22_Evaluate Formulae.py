# Given four inputs that are stored in variables a, b, c, and d. 
# Write an expression to evaluate the following formula. 
# Use integer division. The expression should be a single statement.


# Examples:

# Input: a = 10, b = 4, c = 7, d = 9
# Output: 11
# Explanation: The sum of a and b is 14. Dividing it by c gives 2. Adding d to the result gives the final answer 11.
# Input: a = 5, b = 6, c = 8, d = 9
# Output: 10
# Explanation: The sum of a and b is 11. Dividing it by c gives 1. Adding d to the result gives the final answer 10.
# Constraints:

# 1 ≤ a, b, c, d ≤ 100

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

a = int(input())
b = int(input())
c = int(input())
d = int(input())

print((a + b) // c + d)