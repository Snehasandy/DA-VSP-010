"""
Tokens --> Tokens are the building blocks for a script..
Keywords, Literals, Indentifiers, Punctuators, Variables, Operators...

Keywords ---> Keywords are the reserved words in python
There are 35 words in python, which have their own meaning..
if, else, for, while, True, False, None etc...
All keywords are lowercase except True,False,None..

Variables --->  It is a storage placeholder. it is a named memory location..which holds the value.
We can use underscores as a variable, we can start with uppercase,lowercase
but we cannot start with a number,symbols
we also cannot have space in between

name ="SNEHA"
place ="VIZAG"
batch="DA-VSP-010"
age = 22
print(name)
print(place)
print(batch)
print(age)
#1(batch = "da" #you cannot use numbers
#^batch = 'da' #you cannot use symbols
email_id ='snehakillamsetti@gmail.com' #we use underscores to combine multiple words
print (email_id)
_ = 4#underscores asa temp variables
print(_)
True = 45
print (45)#we cannot use keywords as variables names


#Multiassignments of variables
a=10
a,b = 15,'codegnan'
print (a)
print (b)
#a,b = 10,4,'poll'#valieerror
#print(a)
a,b = b,a
print(a)
print(b)
a,b,c,d = 8,4.5,'codegnan',True 
print(a)
print(b)
print(c)
print(d)
#a,b,c,d = 9,4.5,'codegnan',true  #error raises becoz the true is in small letter name error
#print (d)
"""

a,b,c = "codegnan",9,45
print(a,b,c)

##indentifiers --> identifiers given to variables, functions,classes,moddules...
#They also follow the rules of variables..
