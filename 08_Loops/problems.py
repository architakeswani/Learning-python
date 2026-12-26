# ps1 - wap to print multiplication table of a given number using for loop
n = int(input('enter your number: '))
for i in range(1,11):
    print(f"{n} X {i} = {n*i}")

# ps2 - wap to greet all the person names stored in a list 'l' & which sarts with S
l = ['Harry', 'Soham', 'Sachin', 'Rahul']
for name in l:
    if(name.startswith('S')):
        print(f'Hello {name}')

# ps 3 - problem 1 using while loop
n = int(input('enter your number: '))
i = 1
while(i < 11):
    print(f"{n} X {i} = {n*i}")
    i = i+1

# ps 4 - wap to find whether a given no is prime or not
n = int(input('Enter your number : '))
for i in range(2,n):
    if(n%i) == 0:
        print('Number is not prime')
        break
else:
    print('Number is prime')
    
# ps 5 - wap to find sum of first n natural nos
n = int(input('Enter Your number : '))
i = 1
sum = 0
while(i<=n):
    sum = sum + i
    i = i+1
print(sum)

# p 6 -wap to calculate the factorial of a given no using while loop
n = int(input('Enter your number : '))
i = 1
mul = 1
while(i <= n):
    mul = mul*i
    i +=1
print(mul)

# p 7 - wap to print the foll star pattern *...**...*** in a triangular way for n = 3
'''
  *
 ***
***** n =3 
'''
n = int(input('Enter your number :'))
for i in range(1,n+1):
    print(" "*(n-i) + "*" * (2*i - 1) )

# p 8 - wap to print the foll pattern
'''
*
**
***
'''
n = int(input('Enter your number : '))
for i in range(1, n+1):
    print("*" * i)

# p 9 - wap to print the foll pattern
'''
***
* *
***
'''
n = int(input('Enter your number : '))
for i in range(1, n+1):
    if(i==1 or i == n):
        print("*" * n)
    else:
        print("*" + " "*(n-2) + "*")

# p 10 - solve p1 but in reverse order
n = int(input('enter your number: '))
for i in range(1, 11):
    print(f"{n} X {11-i} = {n*(11-i)}")
'''
1 -- 10 dono ka sum is 11
2 -- 9 dono ka sum is 11
3 -- 8 dono ka sum is 11 i.e n


'''