# Design a class Student that models a student record and maintains a link to another student representing their best friend. A self-referential class contains a reference to an object of its own type, serving as the foundational building block for linked lists, trees, and graphs.

# The Student class must support the following methods:

# Student(id, name): Constructor that initializes a student with an integer id, a string name, and sets the best friend reference to null.

# void setBestFriend(Student friend): Sets the given friend reference as this student's best friend.

# void changeBestFriend(Student new_friend): Updates this student's best friend reference to point to new_friend.

# Student getBestFriend(): Returns the reference to the current student's best friend. If no best friend has been assigned, returns null.

# Given a sequence of q queries queries[][] represented in numeric form:

# 1 id name - Create a new student with id and name.

# 2 id1 id2 - Set student id2 as the best friend of student id1.

# 3 id1 id2 - Change student id1's best friend to student id2.

# 4 id - Retrieve the name of student id's best friend, or return "null" if none exists.

# The driver code processes the queries, maintains the created student records, invokes the corresponding methods, and prints the result for each query of type 4. You only need to implement the Student class.

# Examples:

# Input: queries[][] = [[1, 1, "Alice"], [1, 2, "Bob"], [2, 1, 2], [4, 1]]
# Output: ["Bob"]
# Explanation: 
# Query 1 1 Alice: Student(1, "Alice") is created.
# Query 1 2 Bob: Student(2, "Bob") is created.
# Query 2 1 2: Alice sets Bob as her best friend.
# Query 4 1: Returns Alice's best friend, which is "Bob".
# Input: queries[][] = [["1", "101", "Charlie"], ["4", "101"], ["1", "102", "David"], ["1", "103", "Emma"], ["2", "101", "102"], ["3", "101", "103"], ["4", "101"]]
# Output: ["null", "Emma"]
# Explanation:
# Query 1 101 Charlie: Charlie is created. 
# Query 4 101: Charlie has no best friend yet, so it returns "null". 
# Query 1 102 David & Query 1 103 Emma: David and Emma are created. 
# Query 2 101 102: Charlie sets David as his best friend. 
# Query 3 101 103: Charlie changes his best friend to Emma. 
# Query 4 101: Charlie's best friend is now "Emma".
# Constraints:

# 1 ≤ q ≤ 105
# 1 ≤ id ≤ 105
# 1 ≤ name ≤ 20
# All created student id values are unique.
# For query types 2, 3, and 4, the referenced id values are guaranteed to exist.

# Expected Complexities
# Time Complexity: O(q)
# Auxiliary Space: O(1)

class Student:
    # Constructor to initialize student details
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name
        self.bestFriend = None

    # Function to set the initial best friend
    def setBestFriend(self, friend_student: "Student") -> None:
        self.bestFriend = friend_student

    # Function to update the best friend reference
    def changeBestFriend(self, new_friend: "Student") -> None:
        self.bestFriend = new_friend

    # Function to return the best friend reference
    def getBestFriend(self) -> "Student":
        return self.bestFriend