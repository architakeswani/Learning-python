# ps 1 -print entered username followed by gafternoon
username = input('Enter your name : ')
print('Good Afternoon, ' , username, '!')
print(f'Good Afternoon, {username} !')   #f mtlb ism hum direct variable add kr skte h 

# ps 2 - prgrm to print fill name and date in letter template
letter = '''
Dear <|name|>,
You are selected!
Date: <|date|>
'''
name = input('Enter your name : ')
date = input('Enter date : ')
letter = letter.replace('<|name|>', name)
letter = letter.replace('<|date|>', date)
print(letter)

# ps 3 - prgrm to detect double space in a string
x = 'abc  def'
if '  ' in x:
    print('double space is present')#soln 1

print(x.find('  ')) #soln 2 if ans is -1 means no double space is present otherwise it will give index of first occurence of double space

# ps 4 - prgrm to replace double space with single space
x = x.replace('  ', ' ')
print(x) 

# ps 5 - prgrm to format letter using escape sequence
Letter = "Dear Harry, \nThis \"Python course\" is nice. \nThanks!"
print(Letter)
