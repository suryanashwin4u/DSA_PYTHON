# Given three integers a, d and n. Where a is the first term, d is the common difference of an A.P. Calculate the nth term of A.P. 

# Examples: 

# Input: a = 5, d = 2, n = 5 
# Output: 13 
# Explanation: The terms are 5, 7, 9, 11, 13. The 5th term is 13. 
# Input: a = 10, d = 10, n = 101 
# Output: 1010 
# Explanation: The terms are 10, 20, 30, and so on. Each term is 10 more than the previous one, so the 101st term is 10 + 100 * 10 = 1010. 
# Constraints:

# 1 ≤ a, d, n ≤ 103

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

a = int(input())
d = int(input())
n = int(input())

nth_term = a + (n - 1) * d
print(nth_term)