# pr 1 - creat a class programmer for storing information of few programmers working at microsoft
class programmer:
    company = 'Microsoft'
    salary = 50000

    def __init__(self , name , age ):
        self.name = name 
        self.age = age


h = programmer('Harry', 34)
print(h.name , h.age, h.salary, h.company)
a = programmer('Archita', 27)
print(a.name , a.age, a.salary, a.company)
a
k= programmer('Krish', 30)
print(k.name , k.age, k.salary, k.company)

# pr 2 - write a class "calculator" capable of finding square, cube and squareroot of a no.
class Calculator:
    def __init__(self, n):
        self.n = n

    def square(self):
        print(f"The square is : {self.n*self.n}")
    def cube(self):
        print(f"The cube is : {self.n*self.n*self.n}")
    def squareroot(self):
        print(f"The squareroot is : {self.n**1/2}")

    
n1 = Calculator(4)
n1.square()
n1.cube()
n1.squareroot()

# p3 -



# p4 - add a static method in p2 to greet the user with hello
class Calculator:
    def __init__(self, n):
        self.n = n

    def square(self):
        print(f"The square is : {self.n*self.n}")
    def cube(self):
        print(f"The cube is : {self.n*self.n*self.n}")
    def squareroot(self):
        print(f"The squareroot is : {self.n**1/2}")

    @staticmethod
    def greet():
        print('Hello!!')

n1 = Calculator(4)
n1.greet()
n1.square()
n1.cube()
n1.squareroot()
