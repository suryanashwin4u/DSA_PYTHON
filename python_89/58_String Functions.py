# Given two strings s1 and s2, perform the following operations on s1:

# trim() should remove all leading and trailing spaces from s1.
# exists() should find the first occurrence of s2 in s1 and return its index. If s2 is not present, return -1.
# titleIt() should convert the first character of each word in s1 to uppercase.
# casesSwap() should swap the case of every character in s1.
# Implement these operations and return the required results.

# Examples:

# Input: s1 = "hello", s2 = "llo"
# Output:
# hello 
# 2 
# Hello 
# HELLO
# Input: s1 = " Hello World ", s2 = "geek"
# Output:
# Hello World
# -1
# Hello World
# hELLO wORLD


class Solution:
    def trim(self, s1):
        # Removes leading and trailing spaces
        return s1.strip()

    def exists(self, s1, s2):
        # Returns the starting index of s2 in s1, or -1 if not found
        return s1.find(s2)

    def titleIt(self, s1):
        # Capitalizes the first character of each word
        return s1.title()

    def casesSwap(self, s1):
        # Swaps uppercase to lowercase and vice versa
        return s1.swapcase()