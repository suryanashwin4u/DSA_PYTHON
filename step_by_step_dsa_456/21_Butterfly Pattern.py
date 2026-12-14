# Given a number n, print Butterfly pattern using '*' character. 
# The pattern contains 2n - 1 rows, with the upper half expanding from 1 to n stars on each side and the lower half contracting from n - 1 to 1 star on each side, with spaces separating the two halves.

# Expected Complexities
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)


class Solution:
    def printButterflyPattern(self, n):
        # Upper half (1 to n)
        for i in range(1, n + 1):
            stars = "*" * i
            spaces = " " * (2 * (n - i) - 1)
            if i == n:
                print("*" * (2 * n - 1))
            else:
                print(f"{stars}{spaces}{stars}")

        # Lower half (n - 1 down to 1)
        for i in range(n - 1, 0, -1):
            stars = "*" * i
            spaces = " " * (2 * (n - i) - 1)
            print(f"{stars}{spaces}{stars}")
