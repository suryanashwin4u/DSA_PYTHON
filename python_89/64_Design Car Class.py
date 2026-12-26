# You are tasked with designing a basic Vehicle Information System. As part of this system, you need to create a class named Car that represents a car with the following properties:

# - brand (string): the brand name of the car
# - model (string): the model name of the car
# - year (int): the manufacturing year of the car

# You need to implement the following :

# Constructor to initialize these properties when a new object is created. 
# A method named displayDetails() that prints all the details of the car in the following format:
# Car Details:
# Brand: <brand>
# Model: <model>
# Year: <year>
# Examples:

# Input: brand = "Ford", model = "Mustang", year = 1969
# Output:
# Car Details:
# Brand: Ford
# Model: Mustang
# Year: 1969
# Input: brand = "Toyota", model = "Camry", year = 2020
# Output:
# Car Details:
# Brand: Toyota
# Model: Camry
# Year: 2020
# Constraints:

# 1 ≤ brand.size(), model.size() ≤ 20
# 1900 ≤ year ≤ 3000
# brand consists of English alphabets, digits, spaces, and -
# model consists of English alphabets, digits, spaces, and -

# Expected Complexities
# Time Complexity: O(1)
# Auxiliary Space: O(1)

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def displayDetails(self):
        print("Car Details:")
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")

class Solution:
    def fun(self, brand, model, year):
        car = Car(brand, model, year)
        car.displayDetails()