# class
class Employee:
    age = 25
    salary = 30000 # this is class attribute

    def __init__(self , name , age , language ): # this is dunder method 
        self.name = name 
        self.age = age
        self.language = language
        print('Hello!!!!!') # which is automatically called

    def getInfo(self): # we can create functions inside a class 
        print(f"The age is {self.age}. The salary is {self.salary} ")
        # we have given self as an argument bcoz when we call the function in a object it can properly provide the output or result

    @staticmethod    
    def greet():
        print('Good Morning!')

harry = Employee("archuu", 20, 'Python')
#harry.name = 'Harry' #this is an instance attribute
#harry.age = 34
harry.greet()
harry.getInfo()
print(harry.name , harry.age )

priya = Employee("priya", 20, 'Python')
print(priya.salary , priya.name, priya.age)