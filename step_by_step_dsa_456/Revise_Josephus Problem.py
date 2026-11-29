# You are playing a game with n people standing in a circle, numbered from 1 to n. Starting from person 1, every kth person is eliminated in a circular fashion. The process continues until only one person remains.
# Given integers n and k, return the position (1-based index) of the person who will survive.

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(n)

class Solution:
    def josephus(self, n, k):
        def solve(people):
            if people == 1:
                return 0  # 0-based index for 1 person
            return (solve(people - 1) + k) % people

        return solve(n) + 1  # Convert 0-based index to 1-based position