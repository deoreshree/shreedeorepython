# Q10. Mini Project - Combined Concepts
# Simple Math Utility Program

import math
import random

# Lambda function to calculate square
square = lambda x: x * x

# Normal function using math module to calculate power
def calculate_power(base, exp):
    return math.pow(base, exp)

# Function to generate a random number
def generate_random():
    return random.randint(1, 100)

# Main program using while loop
while True:
    print("\n===== Simple Math Utility =====")
    print("1. Square of a Number")
    print("2. Power of a Number")
    print("3. Generate Random Number")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        num = float(input("Enter a number: "))
        print("Square =", square(num))

    elif choice == 2:
        base = float(input("Enter base: "))
        exp = float(input("Enter exponent: "))
        print("Power =", calculate_power(base, exp))

    elif choice == 3:
        print("Random Number =", generate_random())

    elif choice == 4:
        print("Thank you for using Math Utility Program!")
        break

    else:
        print("Invalid choice! Please try again.")

# Concepts Used:
# 1. Lambda Function - square calculation
# 2. Normal Function - power calculation
# 3. Math Module - math.pow()
# 4. Random Module - random.randint()
# 5. While Loop - menu repetition
# 6. Conditional Statements - menu selection11