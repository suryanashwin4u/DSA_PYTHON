# Given a number n, the task is to print:

# "Positive" if the number is greater than 0.
# "Negative" if the number is less than 0.
# "Zero" if the number is equal to 0.
# Print the result without adding a line break statement.

# Examples:

# Input: a = 5
# Output: Positive
# Explanation: Since 5 is greater than 0, print "Positive".
# Input: a = -3
# Output: Negative
# Explanation: Since -3 is less than 0, print "Negative".
# Input: a = 0
# Output: Zero
# Explanation: Since the number is equal to 0, print "Zero".
# Constraints:

# -10^5 ≤ a ≤ 10^5

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

n = int(input())

if n > 0:
    print("Positive", end="")
elif n < 0:
    print("Negative", end="")
else:
    print("Zero", end="")