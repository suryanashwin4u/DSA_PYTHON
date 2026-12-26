# Implement classes Shape and Square to demonstrate abstraction.

# Shape is an abstract class with attribute color, a concrete method getColor() returning color and an abstract method getArea()
# Square inherits from Shape with attribute side (float), constructor with parameters color and side). The constructor calls super with color. The Square  class also has setter methods side, and method getArea() returning side * side.
# Note: The driver code handles class instantiation and output printing.

# Examples:

# Input: color = "red", side = 5.0
# Output: red 25.0
# Explanation: Shape has color "red". Square inherits color "red", has side 5.0, and area 5.0 * 5.0 = 25.0.
# Input: color = "blue", side = 2.5
# Output: blue 6.25
# Explanation: Shape has color "blue". Square inherits color "blue", has side 2.5, and area 2.5 * 2.5 = 6.25.
# Constraints:

# 1 ≤ color.size() ≤ 10
# 1 ≤ side ≤ 200
# color consists only of lowercase English alphabets

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

from abc import ABC, abstractmethod


class Shape(ABC):
    def __init__(self, color: str):
        self.color = color

    def getColor(self) -> str:
        return self.color

    @abstractmethod
    def getArea(self) -> float:
        pass


class Square(Shape):
    def __init__(self, color: str, side: float):
        super().__init__(color)
        self.side = side

    def setSide(self, side: float) -> None:
        self.side = side

    def getArea(self) -> float:
        return self.side * self.side