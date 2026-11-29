# Take a boolean value a as an input. The program should display its numeric representation:

# 1 for "true"
# 0 for "false"
# Examples: 

# Input: a = true
# Output: 1
# Input: a = false
# Output: 0

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

a = input().strip().lower()
print(int(a == "true"))