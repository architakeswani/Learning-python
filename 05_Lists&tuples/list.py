newlist = ['archita', 'krish', 122, True, 78.98]
print(newlist[3])
print(newlist[1:4])
newlist[3] = False
print(newlist)
print(len(newlist))
print(newlist[0:4])

# list methods
nl = [12, 34, 56, 77 , 89 , 90 ,200 , 450, 1000]
print(nl.pop(3))
nl.remove(56)
print(nl)
nl.insert(3, 47)
print(nl)
nl.sort()
print(nl)
nl.reverse()
print(nl)
nl.append(100)
print(nl)