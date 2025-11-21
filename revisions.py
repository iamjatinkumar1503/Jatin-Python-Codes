# # def prime_number(n):
# #     if n<=1:
# #         return False
    
# #     for i in range (2,int(n**0.5)+1):
# #         if  n % i == 0:
# #             return False
# #     return True

# # num = int(input("enter your number"))

# # if prime_number(num):
# #     print(f"{num} is a prime number ")
# # else:



# # def palindrom(text):
# #     text = text.lower()
# #     reversed_text = ""

# #     for ch in text:
# #         reversed_text = ch + reversed_text
# #         return text == reversed_text
    
# # word = (input("enter your word "))

# # if palindrom(word):
# #     print(f"{word} is a palindrom ")
# # else:
# #     print(f"{word} is not a palindrom ")

# # def odd_even_number(n):
# #     if n % 2 == 0:
# #         print(f"{num} is a even  number")
# #     else:
# #         print(f"{num} is a odd number ")

# # num = int(input("enter your number "))

# # # odd_even_number(num)


# # def prime_number(n):
# #     if n<=1:
# #         return False
# #     for i in range(2, int(n**0.5)+ 1):
# #         if n%i == 0:
# #             return False
# #         return True
# # num = int(input("enter your number "))

# # if prime_number(num):
# #     print(f"{num} is a prime number ")

# # else:
# #     print(f"{num} is not a prime number ")



# # def perfect_number(n):
# #    if  n<=0 :
# #       return False 
    
# # ATM


# balance = 54695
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

   

# # def marks():
# #     eng = int(input("enter your eng number = "))
# #     math =  int(input("enter your math number = "))
# #     hindi =  int(input("enter your hindi number = "))
# #     science =  int(input("enter your science number = "))
# #     totalsubject = int(input("no of subject"))

# #     result= (eng+hindi+science+math)/totalsubject
# #     print("percentage =",result)

# # marks()    


def discount_calculator(amount):
    # Determine discount based on amount
    if amount >= 15000:
        discount = amount * 5 / 100
    elif amount >= 10000:
        discount = amount * 8 / 100
    else:
        discount = amount * 10 / 100

    # Apply discount
    discounted_amount = amount - discount
    print("bill after discount ", discounted_amount)

    # Calculate GST (18%)
    gst = discounted_amount * 18 / 100

    # Final total after discount and GST
    total = discounted_amount + gst

    return total


# Input from user
amount = int(input("Enter your amount: "))
bill_after_discount = discount_calculator(amount)

print("Total bill after discount and GST:", bill_after_discount)


