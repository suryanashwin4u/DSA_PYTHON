# Given a number n, print all numbers from 0 to n in increasing order in a single line using a while loop.

# Examples:

# Input: n = 3
# Output: 0 1 2 3
# Explanation: Numbers from 0 to 3 in increasing order are 0 1 2 3.
# Input: n = 5
# Output: 0 1 2 3 4 5
# Explanation: Numbers from 0 to 5 in increasing order are 0 1 2 3 4 5.
# Constraints:

# 0 ≤ n ≤ 100

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(1)

n = int(input())
i = 0
# code here
while i<=n:
    print(i,end=' ')
    i=i+1