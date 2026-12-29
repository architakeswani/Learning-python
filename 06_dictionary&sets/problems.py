# ps1 - prgrm to create dictionary of hindi words with values as their english translation
words = {
    'mai' : 'I',
    'tum' : 'you',
}
print(len(words))
word = input("Enter a word you want to translate: ")
print(words[word])

# ps2 - take input of 8 nos from input and store them in a set and print the set
s = set()
n = input('Enter number 1 :')
s.add(int(n))
n = input('Enter number 2 :')
s.add(int(n))
n = input('Enter number 3 :')
s.add(int(n))
n = input('Enter number 4 :')
s.add(int(n))
n = input('Enter number 5 :')
s.add(int(n))
n = input('Enter number 6 :')
s.add(int(n))
n = input('Enter number 7 :')
s.add(int(n))
n = input('Enter number 8 :')
s.add(int(n))
print(s)

# ps 3 - can we add 18(int) and '18'(string) in a set
s = set()
s.add(18)
s.add('18')
print(s)

# ps 4 - what will be the length?
s = set()
s.add(20)
s.add(20.0)
s.add('20')
print(s)
print(len(s)) #length of this set will be 2 bco 20.0 and 20 are equal i.e no repetition in set so only one of them will be stored in set and '20' is string so it will be stored as well

# ps 5 - what will be the type of s = {}?
s = {}
print(type(s)) # type of this will be dictionary bcoz set is created using s = set() and s = {} is dictionary

# ps 6 - create a dictionary of 4 names and their favourite programming languages 
d = {}
name = input("Enter your name: ")
lang = input("Enter your favourite programming language: ")
d.update({name: lang})
name = input("Enter your name: ")
lang = input("Enter your favourite programming language: ")
d.update({name: lang})
name = input("Enter your name: ")
lang = input("Enter your favourite programming language: ")
d.update({name: lang})
name = input("Enter your name: ")
lang = input("Enter your favourite programming language: ")
d.update({name: lang})
print(d)

# ps 7 - if name of 2 friends are same what wi;; happen in the prblm 6 
# so for eg consider a friend archu the name archu is repeated and the lang is different the 2nd lang will be taken for archu not the 1st one

# ps 8 - if language of 2 friends is same what will happen in the prblm 6
# so for eg consider a friend archu and the lang is python and another friend krish and the lang is also python so both will be stored in the dictionary as keys are different but values are same

# ps 9 - can we change the items of a set after creating it
s = {8, 7, 12, 'Harry', [1,2]}
# No, we cannot change the items of a set after creating it because sets are immutable. However, we can add or remove items from a set.