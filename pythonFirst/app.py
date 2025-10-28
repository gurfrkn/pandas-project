# import docx

# docx.document('employess.txt')

# from student import Student

# student1 = Student("Oscar", "Business", 3.1)
# student2 = Student("Phyllis", "Art", 3.8)
# print(student1.on_honor_roll())
# print(student2.on_honor_roll())

from Chef import Chef
from ChineseChef import ChineseChef

mychef = Chef()

mychef.make_chicken()
mychef.make_special_dish()

myChineseChef = ChineseChef()
myChineseChef.make_fried_rice()

myChineseChef.make_chicken()