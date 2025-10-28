from math import *

name = "Furkan"
# print("Hello, " + name + "!")   
# print("Hello, {}!".format(name)) 

# name = "Mehmet"

# print(f"Hello, {name}!")
# print("Hello, %s!" % name)  

# print("Hello \nFurkan")

# input_str = input("Enter a number: ")
# input_name = input("Enter a name: ")
# print("You entered:", input_str)
# print("this is : ", input_name)

# friends = ["Alice", "Bob", "Charlie"]
# friends = ["Alice", 5, True]

# coordinates = (10.0, 20.0)

# def sayHi(name):
#     print("Hello, " + name + "!")

# sayHi("Furkan")

# def cube(num):
#     return num * num * num

# print(cube(3))

# is_Male = True
# is_Tall = False

# if is_Male and is_Tall:
#     print("he is male and tall")
# elif is_Male and not(is_Tall):
#     print("male but not tall")
# elif is_Tall and not(is_Male):
#     print("tall but not male")
# else:
#     print("she is not")   


# monthsConversions = {
#     "Jan": "January",
#     "Feb": "February",
#     "Mar": "March",
#     "Apr": "April",
#     "May": "May",
#     "Jun": "June",
#     "Jul": "July",
#     "Aug": "August",
#     "Sep": "September",
#     "Oct": "October",
#     "Nov": "November",
#     "Dec": "December",
# }

# print(monthsConversions["Nov"])
# print(monthsConversions.get("Luv", "Not a valid key"))  # default value


# i = 1
# while i <= 10:
#     print(i)
#     i += 1


# for letter in "Furkan":
#     print(letter)   

# for index in range(5, 10):
#     print(index)

# friends = ["Alice", "Bob", "Charlie"]
# for friend in friends:
#     print(friend)       

# for index in range(len(friends)):
#     print(friends[index])   

# for index in range(30):
#     print(index)    



# print(2 ** 3)  # 2^3 = 8

# def raise_to_power(base_num, pow_num):
#     result = 1
#     for index in range(pow_num):
#         result = result * base_num
#     return result

# print(raise_to_power(3, 4))   # 3^4 = 81


# number_grid = [ 
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9],
#     [0]
# ]

# # print(number_grid[0][1])  # Output: 2

# for row in number_grid:
#     for col in row:
#         print(col)

# print(number_grid[1])

# def translate(phrase):
#     translation = ""
#     for letter in phrase:
#         if letter.lower() in "aeiou":
#             if letter.isupper():
#                 translation = translation + "G"
#             else:
#                 translation = translation + "g"
#         else:
#             translation = translation + letter
#     return translation

# print(translate(input("Enter a phrase: ")))

# def getnumber():
#     try:
#         number = int(input("number : "))
#     except:
#         print("Invalid input")
#         getnumber()

# getnumber()

# try: 
#     number = int(input("Enter a number: "))
#     print(number / 0)
# except ZeroDivisionError as err:
#     print(err)
# except ValueError:
#     print("Invalid input")
# except Exception as e:
#     print(e)
# else:
#     print("Hey! no error!")
# finally:    
#     print("This will always execute")


# employeeFile = open("employess.txt", "r")

# # print(employeeFile.read()) 
# # print(employeeFile.readlines()[1])

# for employee in employeeFile.readlines():
#     print(employee)

# employeeFile.close()


# employeeFile = open("index.html", "w")

# employeeFile.write("<h1>This is a new heading</h1>")