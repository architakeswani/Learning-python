# p1 - wap using fns to find greatest of three nos
def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    else:
        return c
print(greatest(45,34,56)) 

# p2 - wap using fns to convert celsius to farenheit
# F = {9}/{5} *C + 32
def CtoF(C):
   return 9/5 * C + 32
C = int(input('Enter temperature in C : '))
print(f"{CtoF(C)}F")

# p3 - how do you prevent a python print() function to print a new line at the end
print('a')
print('b')
print('c' , end="")
print('d' , end="") # end="" helps avoid new line
print(" ")

# p4 - write a recursive function to calculate the sum of first n natural numbers
'''
first 4 nos ka sum -> 1+2+3+4 -> n + (n-1)+...
first 3 nos ka sum -> 1+2+3
first 3 nos ka sum -> 1+2+3
first 2 nos ka sum -> 1+2
 
first n nos ka sum -> n + sum(n-1)
'''
def sum(n):
    if(n==1):
        return 1
    return n + sum(n-1)
n = int(input('Enter a no.'))
print(sum(n))

# p5 - wap using functions to print foll pattern 
'''
***
**
*
'''
def pattern(n):
    i = 0
    while(i<=n):
        print("*"*(n-i))
        i += 1

n = int(input('Enter a no. '))
pattern(n)

# p6 - wa python fn to convert inches to cm
# Centimetres = Inches * 2.54
def ItoC(i):
    return i * 2.54
i = float(input('Enter your number : '))
print(f"{i} inches is equal to {ItoC(i)} cms")

# p7 - wap function to remove a given word from a list and strip it at the same time. 

# p 8 - wap function to print multiplication table of a given no.
def table(n):
    for i in range(1,11):
        print(n*i)
                  
n = int(input('Enter a no. : '))
table(n)