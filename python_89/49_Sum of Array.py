# Given an integer array arr[], return the sum of all elements of arr.

# Examples:

# Input: arr[] = [1, 2, 3, 4]
# Output: 10
# Explanation: 1 + 2 + 3 + 4 = 10.
# Input: arr[] = [1, 3, 3]
# Output: 7
# Explanation: 1 + 3 + 3 = 7.
# Constraints:

# 0 ≤ arr.size() ≤ 105
# 0 ≤ arr[i] ≤ 104

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(1)


class Solution:
    def arraySum(self, arr):
        total = 0
        for num in arr:
            total += num
        return total