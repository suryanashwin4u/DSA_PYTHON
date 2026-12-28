# Implement a class MyStack that supports following operations:

# void push(int x): Insert an element x at the top of the stack.
# void pop(): Remove the element from the top of the stack.
# int peek(): Return the element currently at the top of the stack.
# bool isEmpty(): Return true if the stack is empty, otherwise false.
# int getSize(): Return the number of elements currently in the stack.
# There will be a sequence of queries arr[][]. The queries are represented in numeric form:

# 1 x - Call push(x)
# 2 - Call pop()
# 3 - Call peek()
# 4 - Call isEmpty()
# 5 - Call getSize()
# The driver code will process the queries, call the corresponding functions, and print the outputs of peek(), isEmpty(), getSize() operations. You only need to implement the above five functions.

# Examples:

# Input: arr[][] = [[1 10], [1 30], [3], [5], [2], [4]]
# Output: [30, 2, false]
# Explanation: Queries will process as follows:
# push(10) into the stack.
# push(30) into the stack.
# Return top of the stack, i.e. 30.
# Return current size of the stack, i.e. 2.
# Remove the element from the top of the stack
# Stack is non-empty, i.e. return false.
# Input: arr[][] = [[1 5], [3], [2], [4]]
# Output: [5, true]
# Explanation: Queries will process as follows: 
# push(5) into the stack.
# Return top of the stack, i.e. 5.
# Remove the element from the top of the stack.
# Stack is Empty, i.e. return true.
# Constraints:

# 1 ≤ arr.size() ≤ 100
# 1 ≤ arr[i].size() ≤ 2
# 1 ≤ arr[i][0] ≤ 5
# 1 ≤ x ≤ 100

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

class MyStack:
    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        if self.stack:
            self.stack.pop()

    def peek(self):
        if self.stack:
            return self.stack[-1]
        return -1

    def getSize(self):
        return len(self.stack)

    def isEmpty(self):
        return len(self.stack) == 0