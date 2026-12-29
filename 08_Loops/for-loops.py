# print 1 to 6
for i in range(0,7):
    print(i)

s = 'Archita'
for i in s:
    print(i)

l = [12, 234, 'ak', False]
for i in l:
    print(i)

t = (67, 56, 445)
for i in t:
    print(i)

# for loop with else
l = [1, 45, 67]
for i in l:
    print(i)
else:
    print('done')

# for loop with break
for i in range(0,10):
    if(i == 5):
        break # break ka mtlb h ki loop s bahar aajao no more printing or running of loop
    print(i)

# for loop with continue
for i in range(0,10):
    if(i==5):
        continue #continue ka mtlb h ki is particular iteration ko skip kro and aage loop continue kro
    print(i)

# for loop with pass
for i in range(0,10):
    pass #pass mtlb ki agr mujhe for loop baadm chlana h aur abi while loop chlana h toh pass ko use kr skte h
i= 0
while(i<10):
    print(i)
    i = i+1