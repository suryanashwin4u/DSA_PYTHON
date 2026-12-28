# Given two lists names and marks of the same length, where names[i] represents the name of a student and marks[i] represents the marks of that student, create a dictionary that stores each student's name as a key and their marks as the corresponding value.

# All student names are unique.

# Examples:

# Input: names = ["john", "ala", "ilia", "sudan", "mercy"], marks = [100, 200, 150, 80, 300]
# Output: ["john": 100, "ala": 200, "ilia": 150, "sudan": 80, "mercy": 300]
# Explanation: Each student's name is stored as a key with their corresponding marks as the value.
# Input: names = ["alice", "bob", "charlie"], marks = [90, 85, 95]
# Output: ["alice": 90, "bob": 85, "charlie": 95]
# Explanation: The dictionary contains each student name along with their corresponding marks.
# Constraints:

# 1 ≤ |names|, marks.size() ≤ 10^4

# Expected Complexities
# Time Complexity: O(n)
# Auxiliary Space: O(n)


def dictFromLists(names, marks):
    return dict(zip(names, marks))