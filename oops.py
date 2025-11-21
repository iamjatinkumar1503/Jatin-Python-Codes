# # # Examples ---------------- 

# # class Person:

# #     def __init__(self,name,age):
# #         self.name = name
# #         self.age = age

# #     def main(self):
# #         print(f"my name is {self.name} , and my age is {self.age}")

# # a = input("enter your name =")
# # b = int(input("enter your age ="))


# # p1 = Person("jatin", 20)
# # p2 = Person("ram",34)
# # p3 = Person(a,b)
# # p3.main()
# # p1.main()
# # p2.main()





# class Animal:
#     def __init__(self, animalName, age):
#         self.animalName = animalName
#         self.age = age

#     def call(self):
#         print(f"{self.animalName}, {self.age}")


# class Dog(Animal):
#     def __init__(self, animalName, age, breed, weight):
#         super().__init__(animalName, age)  # call parent constructor
#         self.breed = breed
#         self.weight = weight

#     def call(self):
        # override the parent's call() method (optional)
#         print(f"{self.animalName} , {self.age} years old, ({self.breed}), {self.weight} kg")

# a = input("Enter your Dogname =")
# b = int(input("enter your age ="))
# c = input("enter your dogBreed =")
# d = int(input("enter your weight ="))

# d1 = Dog(a,b,c,d)
# d1.call()




# class car :
#     def __init__(self,brand,colour,manfucturing_year):
#         self.brand = brand
#         self.colour = colour 
#         self.manfucturing_year = manfucturing_year

#     def call(self):
#         print(f"{self.brand}, {self.colour} , {self.manfucturing_year} year ")


# a = input("enter your car name = ")
# b = input("enter car colour ")
# c = int(input("enter manfucturing year "))


# car1 = car(a,b,c)
# car1.call()


# class product :
#     def __init__(self,brand,price,expiry):
#         self.brand = brand
#         self.price = price
#         self.expiry = expiry

#     def call(self):
#         print(f"{self.brand}, {self.price}rs , {self.expiry} year ")


# a = input("enter your brand name = ")
# b = int(input("enter price "))
# c = int(input("enter expiry year "))


# product = product(a,b,c)
# product.call()


# class school:
#     def __init__(self,name,standard,age):
#         self.name = name
#         self.standard = standard
#         self.age = age 

#     def call (self):
#         print(f"{self.name}\n{self.standard}th\n{self.age} year\n ") 

# class parent(school):
#     def __init__(self, name, standard, age, parent_name , parent_occupation ):
#         super().__init__(name, standard, age)
#         self.parent_name = parent_name
#         self.parent_occupation = parent_occupation
         
#     def call (self):
#         print(f"NAME = {self.name}\n CLASS =  {self.standard}th\n AGE = {self.age}year\n FATHER NAME =  mr {self.parent_name}\n PARENT OCCUPTION = {self.parent_occupation }")


# a = input("enter your name : ")
# b= int(input("enter your class :"))
# c = int(input("enter your age : "))
# d = input("enter your parent name :")
# e = input("enter your parent occuption : ")

# school = parent(a,b,c,d,e)
# school.call()

# Polymorphism


# # # exmaple 1 
# # class lion():
# #     def sound (self):
# #         return "meow!"

# # class tiger():
# #     def sound (self):
# #         return "gurrrr!"

# # class cow ():
# #     def sound(Self):
# #         return "mauuu!"

# # animals =  [lion(),cow(), tiger()]
# # for a in animals:
# #     print(a.sound())


# # # exmaple 2 

# # class name1():
# #     def student_name(self):
# #         return a
# # class name2():
# #     def student_name(self):
# #         return b
# # class name3():
# #     def student_name(self):
# #         return c

# # students = [name1(),name2(),name3()]

# # a = input("enter your name ")
# # b = input("enter your name ")
# # c = input("enter your name ")
# # for k in students:
# #     print(k.student_name())

# # example 3

# class product :
#     def __init__(self,brand,price,expiry):
#         self.brand = brand
#         self.price = price
#         self.expiry = expiry

#     def call(self):
#         print(f"{self.brand}, {self.price}rs , {self.expiry} year ")


# a = input("enter your brand name = ")
# b = int(input("enter price "))
# c = int(input("enter expiry year "))


# product = product(a,b,c)
# product.call()
  


# from abc import ABC, abstractmethod 

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

#     @abstractmethod
#     def perimeter(self):
#         # pass


# class Rectangle(Shape):
#     def __init__(self, w, h):
#         self.w = w4
#         self.h = h

#     def area(self):
#         return self.w * self.h

#     def perimeter(self):
#         return 2 * (self.w + self.h)


# # Usage
# rect = Rectangle(4, 5)
# print("Area:", rect.area())
# print("Perimeter:", rect.perimeter())


# from abc import ABC , abstractmethod
# class shape(ABC):
#     abstractmethod
#     def area(self):
#         pass

#     abstractmethod
#     def perimeter(self):
#         pass

# class sqauare(shape):
#     def __init__(self,w):
#         self.w = w

#     def area(self):
#         return self.w*self.w
    
#     def perimeter(self):
#         return 2*self.w
    
# width = int(input("enter your width : "))
# sq = sqauare(width)

# print("area of square", sq.area())
# print("perimeter of square", sq.perimeter())
        
# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

#     @abstractmethod
#     def volume(self):
#         pass


# class Sphere(Shape):
#     def __init__(self, r):
#         self.r = r

#     def area(self):
#         return 4 * 3.14 * self.r ** 2   # surface area

#     def volume(self):
#         return (4/3) * 3.14 * self.r ** 3


# # Infinite loop
# while True:
#     radius = int(input("Enter your radius (or 0 to exit): "))

#     if radius == 0:
#         print("Program stopped.")
#         break

#     k = Sphere(radius)
#     print("Surface area of sphere:", k.area())
#     print("Volume of sphere:", k.volume())
#     print("ghr jaa ab chuttiiii bye  ")

# from abc import ABC , abstractmethod
# class shape(ABC):
#     @abstractmethod
#     def tsa (self):
#         pass
  
# class cone(shape):
#     def __init__(self,r,l):
#         self.r = r
#         self.l = l

#     def tsa(self):
#         return 3.14*self.r*self.l + 3.14*self.r**2
    
# while True:
#     r = int(input("enter your number r : "))
#     l = int(input("enter your number : "))

#     if r == 0 or l == 0:
#         print("Radius or slant height cannot be zero. Exiting... ")
#         break

#     cone_measure = cone(r,l)
#     print("Tsa of cone ", cone_measure.tsa())


def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_i = i
        for j in range(i+1, n):
            if arr[j] < arr[min_i]:
                min_i = j
        arr[i], arr[min_i] = arr[min_i], arr[i]
    return arr

print(selection_sort([5, 2, 9, 1,99,100,89,56,789,45879,12364]))





        

    



        






        
    



