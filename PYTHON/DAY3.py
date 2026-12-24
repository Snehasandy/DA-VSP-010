"""
#literals  --> these are the constants assigned to a variables
name = 'codegnan'
age = 9
price = 45.54
validation = False
print(price)
print(type(price)) #returns the datatypes of an object
print(type(validation))

#punctuators --> they help us in storing data --> [],(),{}
 #[] -->lists,() --> tuples,{} -->dictionaries and sets


#operators--> operators performs operation over operands
#+,-,*,/,**,%(modulus),//

price = 1250
discount = 0.10
tax = 0.05
bill = (price - (price*discount))
final_bill = bill +(bill*tax)
print(final_bill)

#Datatype --> builtin datatypes --> numeric datatypes, boolean datatypes
#none type,sequences (collections) ---> strings,lists,tuples,sets,dictionaries
#(mapping)
#Python bhy default allows type (Implicit)

#Numeric -->in python maianly we have 3 types they are -->int, float,complex
#integer--> fixed quantites 0-9-->base10
age=22
print(age)
print(type(age))

#float -->discount,prices,weights,temp,pressure,humidity...which is in points
discount = 0.5
temperature = 23.4
pressure = 2.43
rainfall = 12.43
print(rainfall)
print(type(rainfall))


#complex --> real and imaginary
#we should not use 'i'in python coz it takes it as a variable or else it has a value for example :
i4 =23
data = 3+i4
print(data)
#we use "j" instead of "i"
data = 2+3j
print(data)
print(type(data))

#boolean --> validations True/False
validation = True
print(validation)
print(type(validation))
"""


#Typecasting--> Conversion of one type to another value type
# int-->float,complex,bool.
#every builtin datatype is a builtin function
age =3
b=float(age)
print(b)
print(type(b))
c=float(2)
print(c)
d=complex(age) #converting to complex type..
print(d)
e=bool(age)  #bool(anything)-->True,bool(nothing)-->False
print(e)
print(type(e))


























