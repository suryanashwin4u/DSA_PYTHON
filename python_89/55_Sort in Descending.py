# Given an array arr[] of integers, sort the array in descending order, driver code will print arr to verify the solution.

# Examples :

# Input: arr = [324, 5, 2, 2]
# Output: 324 5 2 2
# Input: arr = [54, 43, 2, 1, 5]
# Output: 54 43 5 2 1
# Constraints:

# 1 ≤ arr.size() ≤ 103
# 0 ≤ arr[i] ≤ 103

# Expected Complexities
# Time Complexity: O(n log n)
# Auxiliary Space: O(1)

class Solution:
    def sortInDesc(self, arr):
        arr.sort(reverse=True)
        return arr