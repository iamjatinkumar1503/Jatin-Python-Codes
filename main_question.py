# 1. Find the factorial number using function -------------

# def factorial(n):
#     fact = 1

#     for i in range(1,n + 1):
#         # fact = fact * i
#     return fact


# num = int(input("Enter a number: "))

# if num < 0:
#     print("Factorial does not exist for negative numbers.")
# else:
#     print(f"The factorial of {num} is {factorial(num)}")



# 2. find perfect number by using function

# def perfect_number(n):
#     if n <= 0:
#         return False
    
#     sum_of_divisors = 0

#     for i in range(1,n):
#         if n % i == 0:
#             sum_of_divisors += i

#     return sum_of_divisors == n

# num = int(input("Enter a number: "))

# if perfect_number(num):
#     print(f"{num} it is a perfect number ")

# else:
#     print(f"{num} it is not a perfect number")


        
# 3. find prime number using function

# def is_prime(n):
#     if n <= 1:
#         return False

#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True


# num = int(input("enter your number = "))

# if is_prime(num):
#     print(f"{num} it is prime number")

# else:
#     print(f"{num} it is not prime number ")


# 4. find palidrom using function 

# def palindrome(text):
#     text = text.lower()
#     reversed_text = ""

#     for ch in text:
#         reversed_text = ch + reversed_text

#     return text == reversed_text

# word = input("Enter a word: ")

# if palindrome(word):
#     print(f"{word} it is palindrome")

# else:
#     print(f"{word} it is not a palindrome ")
#   
# 
# question no 5

