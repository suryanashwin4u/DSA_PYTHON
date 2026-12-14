# You are at the side of a river. You are given a m litre jug and a n litre jug . Both the jugs are initially empty. The jugs dont have markings to allow measuring smaller quantities. You have to use the jugs to measure d litres of water . Determine the minimum no of operations to be performed to obtain d litres of water in one of the jugs.
# The operations you can perform are:

# Empty a Jug
# Fill a Jug
# Pour water from one jug to the other until one of the jugs is either empty or full.

# Expected Complexities
# Time Complexity: O(d)
# Auxiliary Space: O(1)

import math


class Solution:

  def minSteps(self, m: int, n: int, d: int) -> int:
    # Target cannot exceed the larger jug capacity
    if d > max(m, n):
      return -1

    # Target must be a multiple of gcd(m, n)
    if d % math.gcd(m, n) != 0:
      return -1

    # Simulate pouring from from_cap to to_cap
    def pour(from_cap: int, to_cap: int) -> int:
      from_jug = from_cap
      to_jug = 0
      steps = 1  # Step 1: Fill source jug

      while from_jug != d and to_jug != d:
        # Pour water until one jug is empty or full
        transfer = min(from_jug, to_cap - to_jug)
        to_jug += transfer
        from_jug -= transfer
        steps += 1

        if from_jug == d or to_jug == d:
          break

        # Refill source jug if empty
        if from_jug == 0:
          from_jug = from_cap
          steps += 1

        # Empty destination jug if full
        if to_jug == to_cap:
          to_jug = 0
          steps += 1

      return steps

    # Try pouring m -> n and n -> m, return the minimum
    return min(pour(m, n), pour(n, m))