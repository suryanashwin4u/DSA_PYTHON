# Given an array arr[] that contains integers. You need to decrement each element of the array by 1 and return the array.

# Examples:

# Input: arr[] = [54, 43, 2, 1, 5]
# Output: 53 42 1 0 4
# Explanation: Just decrement the numbers by 1.
# Input: arr[] = [324, 5, 2, 2]
# Output: 323 4 1 1
# Explanation: Just decrement the numbers by 1.
# Constraints:

# 1 ≤ n ≤ 100
# 1 ≤ arr[i] ≤ 1000

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(1)

class Solution:
    def decrementArray(self, arr: list[int], n: int) -> list[int]:
        for i in range(n):
            arr[i] -= 1
        return arr