# Given an integer array arr[] and an integer k, fill the entire array with the value k such that every element of the array becomes equal to k.

# Examples:

# Input: arr[] = [1, 2, 3, 4], k = 0
# Output: [0, 0, 0, 0]
# Explanation: Every element of the array is replaced with 0.
# Input: arr[] = [3, 2, 1], k = 7
# Output: [7, 7, 7]
# Explanation: Every element of the array is replaced with 7.
# Input: arr[] = [5], k = -2
# Output: [-2]
# Explanation: The single element in the array is replaced with -2.
# Constraints:

# 1 ≤ arr.size() ≤ 10^5
# -10^9 ≤ arr[i], k ≤ 10^9

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(1)

class Solution:
    def fillArray(self, arr: list[int], k: int) -> None:
        for i in range(len(arr)):
            arr[i] = k