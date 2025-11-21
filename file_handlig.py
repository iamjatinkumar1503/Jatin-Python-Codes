# def write():
#    with open("jatin.file","w") as file:
#       file.write("my name is jatin\n")
#       file.write("my name is nothing\n")
#       file.close()
#       print("file cretaed succesfully")
# write()

# def read():
#     with open("jatin.file","r")as file:
#         content=file.read()
#         print(content)
#         file.close()
# read()

# def append():
#     with open("jatin.file","a")as file:
#         file.write("go schol daily\n")
#         file.close()
# append()
        

# def count():
#     with open("jatin.file", "r") as file:
#         text = file.read()
#         words = text.split()
#         print("Total number of words:", len(words))
# count()



# question 2 

# def write():
#    with open("ja3.file","w") as file:
#       file.write("my name is jatin\n")
#       file.write("my name is nothing\n")
#       file.close()
#       print("file cretaed succesfully")
# write()

# def read():
#    with open("ja3.file","r") as file:
#         content=file.read()
#         print(content)
#         file.close()
# read()

# def append():
#    with open("ja3.file","a") as file:
#         file.write("go school daily\n")
#         file.write("iit computer\n ")
#         file.write("nothing left\n")
#         file.close()
# append()


# def write_file():
#     with open("info.txt", "w") as file:
#         file.write("Python is a powerful language.\n")
#         file.write("File handling is an important concept.\n")
#         file.write("Practice makes you perfect!\n")
#     print("File created and data written successfully!\n")


# def analyze_file():
#     with open("info.txt", "r") as file:
#         content = file.read()

#         lines = content.splitlines()
#         words = content.split()
#         characters = len(content)

#         print("File Content:\n")
#         print(content)
#         print("---------------")
#         print("Total Lines:", len(lines))
#         print("Total Words:", len(words))
        
# question 4 

# import datetime
# print(datetime.date.today())


# question 5

# def greet(name):
#     print(f"hello",{name})

# a = input("enter your name ")
# greet(a)


# question no 6

# import math
# text = input("enter your name ")
# a= int(input("enter your number = "))
# b = int(input("enter your number = "))
# c = a+b

# print(f"{text}"," the sum of a+b = " , c)


# question no 7

# balance = 100000
# pin = 1503

# print("****** Welcome to Jatinn Bank ******")


# entered_pin = int(input("Enter your 4-digit PIN: "))

# if entered_pin != pin:
#     print("Incorrect PIN ")
#     print("Thanks for visiting Jatinn Bank!")
# else:
#     print("Select an option:")
#     print("1. Balance Enquiry")
#     print("2. Withdraw Cash")
#     print("3. Deposit Cash")

#     choice = int(input("Enter your choice (1/2/3): "))

#     if choice == 1:
#         print(f"Your current balance is: {balance}")
#         print("Thanks for visiting Jatinn Bank!")

#     elif choice == 2:
#         amount = float(input("Enter amount to withdraw: "))
#         if amount <= balance:
#             balance -= amount
#             print(f"Withdrawal successful! New balance: {balance}")
#         else:
#             print("Insufficient balance!")
#         print("Thanks for visiting Jatinn Bank!")

#     elif choice == 3:
#         amount = float(input("Enter deposit amount: ₹"))
#         if amount <= 20000:
#             balance += amount
#             print(f"Deposit successful! New balance: {balance}")
#         else:
#             print("You can’t deposit more than ₹20,000 at a time!")
#         print("Thanks for visiting Jatinn Bank!")

#     else:
#         print("Invalid choice. Please select 1, 2, or 3.")
#   
# 
# 
#   question no 8 


# balance = 100000
# pin = 1503

# print("****** Welcome to Jatinn Bank ******")


# entered_pin = int(input("Enter your 4-digit PIN: "))

# if entered_pin != pin:
#     print("Incorrect PIN ")
#     print("Thanks for visiting Jatinn Bank!")
# else:
#     print("Select an option:")
#     print("1. Balance Enquiry")
#     print("2. Withdraw Cash")
#     print("3. Deposit Cash")

#     choice = int(input("Enter your choice (1/2/3): "))

#     if choice == 1:
#         print(f"Your current balance is: {balance}")
#         print("Thanks for visiting Jatinn Bank!")

#     elif choice == 2:
#         amount = float(input("Enter amount to withdraw: "))
#         if amount <= balance:
#             balance -= amount
#             print(f"Withdrawal successful! New balance: {balance}")
#         else:
#             print("Insufficient balance!")
#         print("Thanks for visiting Jatinn Bank!")

#     elif choice == 3:
#         amount = float(input("Enter deposit amount: ₹"))
#         if amount <= 20000:
#             balance += amount
#             print(f"Deposit successful! New balance: {balance}")
#         else:
#             print("You can’t deposit more than ₹20,000 at a time!")
#         print("Thanks for visiting Jatinn Bank!")

#     else:
#         print("Invalid choice. Please select 1, 2, or 3.")


numbers = [5, 2, 9, 1, 7]


for i in range(len(numbers)):
    for j in range(len(numbers) - 1):
        if numbers[j] > numbers[j + 1]:
            # Swap the elements
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print("Ascending order:", numbers)

