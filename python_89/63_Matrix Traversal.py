
# Given a square matrix mat[][], print all its elements in row-major order, where each row is printed in a new line and the elements in a row are printed from left to right.

# Examples:

# Input: mat[][] = [[1 2 3], [4 5 6], [7 8 9]]
# Output: 
# 1 2 3
# 4 5 6
# 7 8 9
# Explanation: The elements of the matrix are printed row by row, from left to right.
# Input: mat[][] = [[5]]
# Output: 5
# Explanation: The matrix contains only one element, which is printed.
# Constraints:

# 1 ≤ mat.size(), mat[i].size() ≤ 100
# 1 ≤ mat[i][j] ≤ 10^6


# Expected Complexities
# Time Complexity: O(n^2)
# Auxiliary Space: O(1)

class Solution:
    def twoDimensional(self, mat: list[list[int]]) -> None:
        for row in mat:
            print(*row)