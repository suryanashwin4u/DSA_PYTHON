# Given a string num representing an integer, typecast it to an integer and return twice its value.

# Examples:

# Input: num = "5"
# Output: 10
# Explanation: Typecast "5" to int and then double it 5 * 2 = 10
# Input: num = "12"
# Output: 24
# Explanation: Typecast "12" to int and then double it 12 * 2 = 24
# Constraints:

# 1 ≤ num.size() ≤ 105
# num consists only of digits

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

num = input().strip()
print(int(num) * 2)