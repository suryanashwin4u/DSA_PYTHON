# Given a number n, print the multiplication table from 1 to 10 for n in a single line, separated by spaces.

# Examples:

# Input: n = 9
# Output: 9 18 27 36 45 54 63 72 81 90
# Input: n = 2
# Output: 2 4 6 8 10 12 14 16 18 20
# Constraints:

# 1 ≤ n ≤ 106


# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

n = int(input())

# Loop from 1 to 10 and print each multiple separated by a space
for i in range(1, 11):
    print(n * i, end=" ")
