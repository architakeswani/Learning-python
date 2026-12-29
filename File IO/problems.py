# p1 - 
f = open("File IO/poems.txt")
poem = f.read()
if('twinkle' in poem):
    print('"Twinkle" is present in the poem ')
else:
    print('"Twinkle" is not present in the poem ')
f.close()