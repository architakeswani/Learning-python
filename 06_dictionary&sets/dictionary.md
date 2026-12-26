dictionary is collection of  key value pairs 
unordered - order matter nhi krta h
mutable - dictionary mey change kr kr skte
dictionary methods:
1. a.items() -> returns all list in form of tuples
2. a.keys() -> prints all the keys
3. a.values() -> prints all the values
a.update() -> a.update(1:'aa' , 2:'bb')
eg lo ki 1:ab tha toh update k baad it will become 1:aa and 2:bb nhi h toh woh add hojyega

print(marks.get('harry2'))
print(marks["harry2"])
ye dono same lg skte h but there is a small difference between them so phla wala will print "None" if key does not exist and 2nd wala will give error for the key that does not exist
