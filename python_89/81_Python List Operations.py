# Implement the following operations on a Python List list:

# insert(list, idx, val): Insert the element val at index idx in the list.
# update(list, idx, val): Update the element at index idx to val.
# remove(list, idx): Remove and return the element at index idx.
# pop(list): Remove and return the last element from the list if the list is not empty; otherwise, return -1.
# clear(list): Remove all elements from the list, making it empty.
# You are given a sequence of q queries[][], represented in numeric form:

# 1 idx val - Call insert(list, idx, val)
# 2 idx val - Call update(list, idx, val)
# 3 idx - Call remove(list, idx)
# 4 - Call pop(list)
# 5 - Call clear(list)
# Note: It is guaranteed that all indices provided for insert(), update(), and remove() operations will be valid (no out-of-bounds indices will be given).

# The driver code will process the queries, call the corresponding functions, and print the outputs of remove() and pop() operations. You only need to implement the above five functions.

# Examples:

# Input: queries = [[1, 0, 10], [1, 1, 20], [1, 1, 15], [2, 1, 25], [3, 0], [4], [4]]
# Output: [10, 20, 25]
# Explanation: Operations on the list will process as follows:
# insert(0, 10): Insert 10 at index 0. list = [10].
# insert(1, 20): Insert 20 at index 1. list = [10, 20].
# insert(1, 15): Insert 15 at index 1. list = [10, 15, 20].
# update(1, 25): Update element at index 1 to 25. list = [10, 25, 20].
# remove(0): Remove and return element at index 0, which is 10. list = [25, 20].
# pop(): Remove and return the last element, which is 20. list = [25].
# pop(): Remove and return the last element, which is 25. list = [].
# Input: queries = [[1, 0, 50], [1, 1, 100], [5], [4], [1, 0, 75], [2, 0, 90], [3, 0], [4]]
# Output: [-1, 90, -1]
# Explanation: Operations on the list will process as follows:
# insert(0, 50): Insert 50 at index 0. list = [50].
# insert(1, 100): Insert 100 at index 1. list = [50, 100].
# clear(): Remove all elements from the list. list = [].
# pop(): List is empty, so return -1.
# insert(0, 75): Insert 75 at index 0. list = [75].
# update(0, 90): Update element at index 0 to 90. list = [90].
# remove(0): Remove and return element at index 0, which is 90. list = [].
# pop(): List is empty, so return -1.
# Constraints:

# 1 ≤ queries.size() ≤ 10^3
# 1 ≤ queries[i].size() ≤ 3
# 0 ≤ queries[i][j] ≤ 10^3

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(1)


class Solution:
    def insert(self, list, idx, val):
        list.insert(idx, val)

    def update(self, list, idx, val):
        list[idx] = val

    def remove(self, list, idx):
        return list.pop(idx)

    def pop(self, list):
        if not list:
            return -1
        return list.pop()

    def clear(self, list):
        list.clear()