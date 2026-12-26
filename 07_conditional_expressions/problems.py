# ps1 - write a program to find the greatest of 4 numbers
num1 = int(input("Enter number 1 : "))
num2 = int(input("Enter number 2 : "))
num3 = int(input("Enter number 3 : "))
num4 = int(input("Enter number 4 : "))

if(num1>num2 and num1>num3 and num1>num4):
    print(num1, " is the greatest number")
elif(num2>num1 and num2>num3 and num2>num4):
    print(num2, " is the greatest number")
elif(num3>num2 and num3>num1 and num3>num4):
    print(num3, " is the greatest number")
else:
    print(num4, " is the greatest number")

# ps 2 - write a prgrm to find out whether student has passed or failed if it requires total % - 40 and each subj ka 33%
marks1 = int(input('Enter Your Marks 1 :'))
marks2 = int(input('Enter Your Marks 2 :'))
marks3 = int(input('Enter Your Marks 3 :'))

total_marks = (marks1 + marks2 + marks3)/300 
total_percentage = total_marks * 100
if(total_percentage >= 40 and marks1 >= 33 and marks2 >= 33 and marks3 >= 33):
    print('You are passed!')
else:
    print('you failed!')

# ps3 - write a prgrm to detect the spam comment
# method 1
comment = input("Enter the comment : ")
if(comment == 'Make a lot of money'):
    print('This is a spam comment')
elif(comment == 'buy now'):
    print('This is a spam comment')
elif(comment == 'subscribe this'):
    print('This is a spam comment')
elif(comment == 'click this'):
    print('This is a spam comment')
else:
    print('This is not a spam comment')

# method 2
p1 = 'Make a lot of money'
p2 = 'buy now'
p3 = 'subscribe this'
p4 = 'click this'

comment = input('Enter your comment : ')
if((p1 in comment) or (p2 in comment) or (p3 in comment) or (p4 in comment)):
    print('This is a spam comment')
else :
    print('This is not a spam comment')

# ps 4 - write a prgrm to find whether a given username has less than 10 characters or not
name = input('Enter Your Name : ')
if(len(name) >= 10):
    print('A given username has 10 or more than 10 characters')
else:
    print('A given username has less than 10 characters')

# ps 5 - write a prgrm to find out whether a given name is present in a list or not
l = ['Harry', 'Archita', 'Krish', 'Rohan', 'Kiran']
name = input('Enter Your name : ')
if(name in l):
    print('Your name is in the list!')
else:
    print('Your name is not in the list!')

# ps6 - write a prgrm to calculate grade of student from his marks
marks = int(input('Enter Your Marks :'))
if(90 < marks <= 100):
    print('Grade of the student is Ex')
elif(80 < marks <= 90):
    print('Grade of the student is A')
elif(70 < marks <= 80):
    print('Grade of the student is B')
elif(60 < marks <= 70):
    print('Grade of the student is C')
elif(50 < marks <= 60):
    print('Grade of the student is D')
else:
    print('Grade of the student is F')

# ps7 - write a prgrm to find out whether a given post is talking about 'Harry' or not
post = input('Enter your post')
if('Harry'.lower() in post.lower()): #.lower() mtlb ki agr harry is in lowercase to ye else wala print kr dega but hume dono chahiye uppercase and lowercase isliye dono check honge
    print('The post is talking about Harry!')
else:
     print('The post is not talking about Harry!')
