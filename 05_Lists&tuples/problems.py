# ps1 - 
fruits = input("Enter seven fruits separated by commas: ")
fruits_list = []
fruits_list.append(fruits)
print(fruits_list)

# ps 2 -
marks1 = int(input("Enter marks1: "))
marks2 = int(input("Enter marks2: "))
marks3 = int(input("Enter marks3: "))
marks4 = int(input("Enter marks4: "))
marks5 = int(input("Enter marks5: "))
marks6 = int(input("Enter marks6: "))
marks7 = int(input("Enter marks7: "))
marks_list = []
marks_list.append(marks1)
marks_list.append(marks2)
marks_list.append(marks3)
marks_list.append(marks4)
marks_list.append(marks5)
marks_list.append(marks6)
marks_list.append(marks7)
marks_list.sort()
print(marks_list)

# ps 5 - count the number of zeros in a tuple
a = (7, 0, 8, 0, 0, 9)
print(a.count(0))