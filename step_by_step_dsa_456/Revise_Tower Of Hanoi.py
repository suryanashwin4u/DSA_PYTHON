# Given n disks, consider three rods: the starting rod(from), the target rod (to), and an auxiliary rod (aux).  
# Initially disks are  placed on the starting rod. 
# The smallest disk is placed on top and the largest at the bottom.

# Calculate the minimum number of moves required to transfer all n disks from the starting rod to the target rod, following these rules:

# Only one disk can be moved at a time.
# A disk can only be placed on top of a larger disk or on an empty rod.
# Find the minimum number of moves needed to complete the task.

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(n)

class Solution:
    def towerOfHanoi(self, n: int, fromm: int, to: int, aux: int) -> int:
        if n == 0:
            return 0
        return (1 << n) - 1  # Same as (2 ** n) - 1, safe up to n = 20
    
