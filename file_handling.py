
# # Create ----------------------------

# # file = open("jatin.txt","w")
# # file.write("this is my first file\n")
# # file.write("this is my second file\n")
# # file.close()


# # Read --------------------- 


# # file = open("jatin.txt","r")
# # content = file.read()
# # print(content)
# # file.close()


# # Update and Append -----------------

# # with open("jatin.txt","a") as file:
# #     file.write("this is my third file\n")
# #     file.close()



# # Delete -----------------------


# # import os 

# # if os.path.exists("jatin.txt"):
# #     print("file exist")
# #     print("file Delete sucessfully")
# # else:
# #     print("file does not exist")

# # os.remove("jatin.txt")



# # import string

# # def word_frequency(filename):
# #     freq = {}
# #     with open(filename, 'r') as file:  
# #         for line in file:
# #             # Remove punctuation and make lowercase
# #             line = line.translate(str.maketrans('', '', string.punctuation)).lower()
# #             for word in line.split():
# #                 freq[word] = freq.get(word, 0) + 1
# #     return freq

# # # Example usage
# # print(word_frequency("big_text.txt"))

# # def count_lines():
# #     with open("sample text","w") as file






# def count_lines():
#     with open("sample.txt", "r") as file:
#         lines = file.readlines()
#         print("Number of lines:", len(lines))

# count_lines()


file =  open("jatinn.txt","w")
file.write('my name is jatin\n')
file.write("i m 20 year old \n")
file.close