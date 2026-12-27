# function defn
def gmrng():
    name = input('Enter your name :')
    print(f"Hello, {name}")

gmrng()
gmrng()
gmrng()
gmrng()
gmrng()
gmrng()#function call

# functions with arguments
def goodDay(name, ending): #here name and ending are arguments
    print('Good Day, ' + name)
    print(ending)

goodDay('Archu', 'Namaste')
goodDay('Archi', 'hello')
goodDay('krish', 'thanks')
goodDay('Archita', 'thankyou')

# default parameter
def goodDay(name, ending = 'Hellloo'): #here name and ending are arguments
    print('Good Day, ' + name)
    print(ending)

goodDay('Archu', 'Namaste')
goodDay('Archi')