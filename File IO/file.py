# open and read the file
f = open("File IO/file.txt")
data = f.read()
print(data)
f.close()

# write in python
st = 'Hello, python is an easy language!!' #this is what you want to write in the file
f = open("File IO/file1.txt", 'w')
#w after the file name indicates write
f.write(st)
f.close()

# read the new file created 
f = open("File IO/file1.txt")
data = f.read()
print(data)
f.close()

# Reading multiple lines form a file
f = open("File IO/file1.txt")
lines = f.readlines()
print(lines)
print(type(lines))
f.close()

# appned the file
st = 'My name is Archuu!' #this is what you want to write in the file
f = open("File IO/file1.txt", 'a')
#a after the file name indicates append i.e add it in the file
f.write(st)
f.close()

# with statement -> used to read the data from the file but no need to close the file 
with open("File IO/file1.txt") as f:
    print(f.read())
