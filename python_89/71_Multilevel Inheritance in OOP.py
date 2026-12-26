# A company wants to store each employee’s personal details (name and age), their employee ID (empId), and, if the employee is a manager, the number of members in their team (teamSize). Implement multi-level inheritance using the following class hierarchy:

# Person → Employee → Manager

# Create the following 2 classes:

# Employee (inherits from Person): Has a method setEmpId() that accepts the employee ID and stores it.

# Manager (inherits from Employee): Has the following methods:

# setTeamSize() accepts the number of team members and stores it.
# display() prints name, age, empId and teamSize, separated by spaces.
# Note:

# The Person class is already implemented. It stores name and age and provides a method setPersonDetails() to set them. You do not need to implement this class.
# The driver code creates an object of the Manager class, sets the name, age, employee ID and team size, and calls display() to print the result.
# Examples:

# Input: name = "Amit", age = 25, empId = 1, teamSize = 5
# Output: Amit 25 1 5
# Explanation: Name is Amit, age is 25, Employee ID is 1 and the manager has 5 members in the team.
# Input: name = "Neha", age = 34, empId = 102, teamSize = 12
# Output: Neha 34 102 12
# Explanation: Name is Neha, age is 34, Employee ID is 102 and the manager has 12 members in the team.

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

class Person:
    def setPersonDetails(self, n, a):
        self.name = n
        self.age = a


class Employee(Person):
    def setEmpId(self, empId):
        self.empId = empId


class Manager(Employee):
    def setTeamSize(self, teamSize):
        self.teamSize = teamSize

    def display(self):
        print(self.name, self.age, self.empId, self.teamSize)