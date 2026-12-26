# Implement a Person class that demonstrates encapsulation. This class should have two “private” attributes:

# name (string) with a default value of “Guest”.
# age (integer) with a default value of 18.
# The class should provide public methods to access and modify these private attributes:

# Getter Methods: getName() and getAge()
# Setter Methods: setName(name) and setAge(age)
# Note: You only need to implement the Person class. Input reading, method calls, and printing the output are all handled by the driver code.

# Example:

# Input: Function calls: [Person(), getName(), setName("John"), setAge(21), getName(), getAge()]
# Output: Guest John 21
# Explanation: A new Person starts with the default name “Guest”. After the setters, the name becomes “John” and the age becomes 21.

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

class Person:
    def __init__(self):
        self.__name = "Guest"
        self.__age = 18

    def getName(self):
        return self.__name

    def setName(self, name):
        self.__name = name

    def getAge(self):
        return self.__age

    def setAge(self, age):
        self.__age = age