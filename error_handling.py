# # try:
# #     10 / 0

# # except ZeroDivisionError:
# #     print("cannot divide by zero");



# # try:
# #     num = int(input("enter your number ="))

# #     result = 10 / num

# # except ZeroDivisionError:
# #     print("cannot divide by zero")

# # else:
# #     print("Result is =",result)



# # try:
# #     num = int(input("enter your number ="))

# #     result = 10 / num

# # except ZeroDivisionError:
# #     print("cannot divide by zero")

# # except ValueError:
# #     print("Invalid number ! Please enter a valid number = ")

# # else:
# #     print("Result is =",result)




# # while True:
# #     try:
# #         num = int(input("Enter your number = "))

# #         result = 10 / num

# #     except ZeroDivisionError:
# #         print("Cannot divide by zero!")

# #     except ValueError:
# #         print("Invalid number! Please enter a valid number.")

# #     else:
# #         print("Result is =", result)

# #     finally:
# #         print("Code ran successfully.\n")

# #     # Ask user if they want to continue

# #     choice = input("Do you want to continue? (yes/no): ").strip().lower()
# #     if choice != "yes":
# #         print("Program exited. Goodbye!")
# #         break


# # def odd_even(num):
# #     try:
# #         if num % 2 == 0:
# #             print(f"{num} is even number")
# #         else:
# #             print(f"{num} is odd number")

# #     finally:
# #         print("code run sucessfully")

# # x =int(input("enter your number "))
# # odd_even(x)

# def voter_age(age):
#     try:
#         age = int(age)  # Convert to integer

#         if age < 18:
#             print(" You are not eligible for voting.")
#         else:
#             print(" You are eligible for voting.")

#     except ValueError:
#         print("❌ Please enter a valid number.")

#     finally:
#         print(" Code ran successfully.")


# # Get user input
# user_input = input("Enter your age: ")
# voter_age(user_input)

# def divide_numbers():
#     try:
#         a = float(input("Enter first number: "))
#         b = float(input("Enter second number: "))
#         result = a / b
#     except (ZeroDivisionError, ValueError) as e:
#         print(f"❌ Error: {e}")
#     else:
#         print(f"✅ Result: {result}")
#     finally:
#         print("🎯 Program finished.")


# divide_numbers()




