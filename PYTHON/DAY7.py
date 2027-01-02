#Comparision operators (Relational operators)
#<,>,<=,>=,=,!= result is always boolean
'''
print(45>35)
price=1500;max_price=5000
print(max_price<price)
#print("siri">21) #typeError
print(4%2==0)   #Arithmetic with comparision
print(250//10!=2)
attendance = 80
daily_exam=75
AI_interview=65
placement_eligibility=True
print(attendance>=75)
#assignment operations---> These operators help us to assign,update the value
# =, +=, -=, =, /=, %=, //=, *=
x,y=9,25
x+=y
print(x)
#print(x-=y)    #syntaxError
name,subject='siri','pfs'
print(name,subject)
name+=subject  #concatenation should be done here
print(name)

x-=y
print(x)
x*=y
print(x)
x/=y
print(x)
x%=y
print(x)
x//=y
print(x)
x**=y
print(x)

name,subject='deepu','jfs'
print(name>subject)
print(name<subject)
print('Deepu' > 'jfs')
print(ord('N'))  #Ordinal is a function which returns ASCII. ASCII values for capital letters---> 65
print(ord('s'))  #ASCII values of lower case ----> 97-112
print(ord('0')) #symbols, digits

#Logical operators---> They rely on multiple condition ---> and, or, not
#and---> needs all conditions to be satisfied
#or----> any one condition to be satisfied
name='tarun'
place='vizag'
print(23>20 and name<place)
attendance=70;daiy_exam=60;project_score=50
print(attendance>=75 and daily_exam>=70 and project_score>=75)

attendance=70;daiy_exam=60;project_score=80
print(attendance>=75 and daily_exam>=70 or project_score>=75)
print(not(attendance>=75))

#Membership Operators---> check for the existance in a collection
#in,not in
student='siri'
batch=['deepu','tarun','siri']
print(student in batch)
print('24' in '245')  #numeric strings
print(24 in [1,2,3,24])
print('name' in {'name':'siri'})    #dictionary only indexed with keys

#Input formatting --> accept input from user --> input()
name=input("enter a value:")
print(name)
print(type(name))
#input() function can accept any type but the result is always ---> str

#integer input
score=int(input("enter the score:"))
print(score)
'''
#float input
score=float(input("enter the score:"))
print(score)
