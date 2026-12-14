# There are times when your answer is a double data type and you want to show the same in scientific format. You need to take a double data type variable as  a and output its value in scientific format upto 4 precision.

# Examples :

# Input: a = 5.43 
# Output: 5.4300e+00
 

# Constraints:

# 1 ≤ a ≤ 100

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

a = float(input().strip())
print(f"{a:.4e}")