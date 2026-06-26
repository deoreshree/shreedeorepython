'''# Function to get a number from the user
def get_number():
    return int(input("Enter a number (0 to exit): "))

# Function to check if a number is even
def is_even(num):
    return num % 2 == 0

# Function to calculate power
# Default exponent is 2 (square)
def power(base, exp=2):
    return base ** exp

# Function to display the result
def show_result(num):
    if is_even(num):
        print(num, "is Even")
    else:
        print(num, "is Odd")

    print("Square =", power(num))
    print("-" * 20)

# Main program using a while loop
while True:
    number = get_number()

    if number == 0:
        print("Program Ended!")
        break

    show_result(number)
def microcontroller():
    agree=int(input("enter a number"))
    if agree==1:
        return 1
    else:
        print("8086 microcontroller  use in iot(internet of things)  ")
microcontroller()
'''

def java():
    
    a=int(input("enter a num"))
    b=int(input("enter a num"))
    add=a+b
    if  add == 0:
        pass
    else:
        print("addition of two num",add)
    
java()