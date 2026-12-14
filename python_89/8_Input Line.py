# Given an input string s that may contain multiple words separated by spaces, read the entire line of input and print it as it is.

# Examples :

# Input: s = "hello world"
# Output: hello world
# Explanation: The entire string "hello world" containing multiple words separated by a space is read and printed as it is.
# Input: s = "Welcome to GeeksForGeeks"
# Output: Welcome to GeeksForGeeks
# Explanation: The full line contains words separated by single spaces. The complete line is read without truncating at spaces and printed.


# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(1)

import sys

s = sys.stdin.readline().rstrip('\n')
print(s)