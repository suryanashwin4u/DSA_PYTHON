# Given two boolean variables x and y, perform the following logical operations:

# p: Logical AND of x and y.
# q: Logical OR of x and y.
# r: Logical NOT of x.
# s: Logical NOT of y.
# Examples:

# Input: x = true, y = false
# Output: false true false true
# Explanation: The given logical operations are performed:
# Logical AND of x and y = false
# Logical OR of x and y = true
# Logical NOT of x = false
# Logical NOT of y = true
# Hence, the output is false true false true.
# Input: x = true, y = true
# Output: true true false false
# Explanation: The given logical operations are performed:
# Logical AND of x and y = true
# Logical OR of x and y = true
# Logical NOT of x = false
# Logical NOT of y = false
# Hence, the output is true true false false.


# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)


x = input().strip().lower() == "true"
y = input().strip().lower() == "true"

# code here
p = x and y
q = x or y
r = not x
s = not y

print(f"{str(p).lower()} {str(q).lower()} {str(r).lower()} {str(s).lower()}",
      end="")
