# # Electric Bill Calculator

# # def calculate_bill(units):
# #     amount = 0
    
# #     # Define slab rates
# #     if units <= 100:
# #         amount = units * 1.50
# #     elif units <= 200:
# #         amount = (100 * 1.50) + ((units - 100) * 2.50)
# #     elif units <= 300:
# #         amount = (100 * 1.50) + (100 * 2.50) + ((units - 200) * 3.50)
# #     else:
# #         amount = (100 * 1.50) + (100 * 2.50) + (100 * 3.50) + ((units - 300) * 4.50)
    
# #     # Add fixed charge
# #     fixed_charge = 50
# #     total = amount + fixed_charge
    
# #     return total


# # # Main program
# # units = float(input("Enter total units consumed: "))
# # bill_amount = calculate_bill(units)

# # print(f"\nElectricity Bill Summary")
# # print(f"-------------------------")
# # print(f"Units Consumed: {units}")
# # print(f"Total Bill: ₹{bill_amount:.2f}")




# # 
# # a = [3, 4, 5, 6, 7]
# # total = 0

# # for i in range(len(a)):
# #     total = total + a[i]
# #     print("total =", total)

# # # bill calcultor

# # def bill(units):
    
# #     amount = 0
   

# #     if units <= 100:
# #         amount = units*1.50
# #     elif units <= 200:
# #         amount = (100*1.50)+((units-100)*2.50 )
# #     elif units <= 300:
# #         amount = (100*1.50)+(100*2.50)+((units-200)*3.50)
# #     else:
# #         amount = (100*1.50)+(100*2.50)+(100*3.50)+((units-300)*4.5)

# #     fixed_charges=50

# #     total = amount + fixed_charges

# #     return total

# # units = float(input("Enter total units consumed: "))
 


# # print("bill =  ",bill(units) )
# numbers = [1, 2, 3, 4, 5,6,8,9,8,7,2]
# total = 0
# for num in numbers:
#     total += num
# print(total)

# list4

# def marks():
#     eng = int(input("enter your eng number = "))
#     math =  int(input("enter your math number = "))
#     hindi =  int(input("enter your hindi number = "))
#     science =  int(input("enter your science number = "))
#     totalsubject = int(input("no of subject"))

#     result= (eng+hindi+science+math)/totalsubject
#     print("percentage =",result)

# marks()    





def discount_calcultor(amount ):
    amount = 0
    # slab
    if amount >= 10000:
        amount = amount * 10/100
    
    elif amount >= 15000:
        amount = amount * 15/100
    
    else:
        amount = amount * 20/100

    gst = amount*18/100

    total = amount + gst

    return total

amount = int(input("enter your amount "))
bill_after_discount = discount_calcultor(amount)










