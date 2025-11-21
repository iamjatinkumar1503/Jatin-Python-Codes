# calcultor

# print("addition 1 ")
# print("subtraction 2 ")
# print("multiply 3 ")
# print("division 4 ")

# a = int(input("enter your first number = "))
# choice = int(input("enter your choice (1,2,3,4) :"))
# b= int(input("enter your  second number = "))

# if choice == 1:
#     print("addition = ",a+b)
# elif choice == 2:
#     print("subtraction = ",a-b)
# elif choice == 3:
#      print("multiplication = ",a*b)
# elif choice==4:
#     if b==0:
#         print("cannot divided by zero ")
#     else:
#         print("division = ",a/b)

# else:
#     print("invaild no ")


# # moderate_calculator.py

# def add(a, b):
#     return a + b

# def subtract(a, b):
#     return a - b

# def multiply(a, b):
#     return a * b

# def divide(a, b):
#     if b == 0:
#         return "Error: Division by zero!"
#     return a / b

# def power(a, b):
#     return a ** b

# def modulus(a, b):
#     if b == 0:
#         return "Error: Division by zero!"
#     return a % b

# def calculator():
#     print("===== Python Moderate Calculator =====")
#     print("Available operations: +, -, *, /, ^ (power), % (modulus)")
    
#     while True:
#         try:
#             a = float(input("Enter first number: "))
#             op = input("Enter operator (+, -, *, /, ^, %): ")
#             b = float(input("Enter second number: "))
#         except ValueError:
#             print("Invalid input! Please enter numeric values.")
#             continue

#         if op == '+':
#             result = add(a, b)
#         elif op == '-':
#             result = subtract(a, b)
#         elif op == '*':
#             result = multiply(a, b)
#         elif op == '/':
#             result = divide(a, b)
#         elif op == '^':
#             result = power(a, b)
#         elif op == '%':
#             result = modulus(a, b)
#         else:
#             print("Invalid operator! Try again.")
#             continue

#         print(f"Result: {result}")

#         cont = input("Do you want to continue? (y/n): ").lower()
#         if cont != 'y':
#             print("Thanks for using the calculator!")
#             break

# # Run the calculator
# if __name__ == "__main__":
#     calculator()


# import math

# a= int(input("enter your number = "))
# b = int(input("enter your power = "))

# print(math.pow(a,b))

# import math


# a = int(input("enter your numbar = "))

# print(math.factorial(a))   






name = input("enter your name : ")
surname = input("enter your surname ")

print(name,surname )





