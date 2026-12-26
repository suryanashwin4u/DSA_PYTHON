# Implement the classes Employee and SalesEmployee to demonstrate inheritance.

# Employee contains attributes id (int) and salary (int), initialized via constructor Employee(id, salary).
# SalesEmployee inherits from Employee, contains an attribute sales (int), and its constructor SalesEmployee(id, salary, sales) invokes Employee's constructor to initialize inherited fields and sets sales.

# Note: The driver code handles instantiation and output printing.

# Examples:

# Input: id = 14, salary = 30000, sales = 20
# Output: 
# 14 30000
# 14 30000 20
# Explanation: Employee has id 14 and salary 30000. SalesEmployee inherits id and salary and has sales 20.
# Input: id = 101, salary = 50000, sales = 0
# Output:
# 101 50000
# 101 50000 0
# Explanation: Employee has id 101 and salary 50000. SalesEmployee inherits id and salary and has sales 0.
# Constraints:

# 1 ≤ id ≤ 103
# 1 ≤ salary ≤ 105
# 0 ≤ sales ≤ 103

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

class Employee:
    def __init__(self, id, salary):
        self.id = id
        self.salary = salary


class SalesEmployee(Employee):
    def __init__(self, id, salary, sales):
        super().__init__(id, salary)
        self.sales = sales