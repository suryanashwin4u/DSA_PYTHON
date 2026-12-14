# Given an integer n representing the number of apples in a bag. You and your friend are picking one apple alternately from the bag. The first attempt is always made by you. The person picking the last apple is declared the winner.

# Return "You" if you win the game, otherwise return "Friend".

# Examples:

# Input: n = 9
# Output: You
# Explanation: Since 9 is odd, you pick the 1st, 3rd, 5th, 7th, and 9th (last) apple.
# Input: n = 4
# Output: Friend
# Explanation: Since 4 is even, your friend picks the 2nd and 4th (last) apple.
# Constraints:

# 1 ≤ n ≤ 100


# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

class Solution:
    def evenOdd(self, n: int) -> str:
        return "You" if n % 2 == 1 else "Friend"