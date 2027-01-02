'''#price as 300,discount is 10%, gst 5% what is final price.
price=float(input())
discount=float(input("enter the discount"))
gst=float(input("enter the GST"))
discounted_price=price-(price*discount)
final_price=discounted_price+(discounted_price*gst)
print(final_price)

#multiple integer inputs
age,score,marks=map(int,input().split())  #space separate values
print(age)
print(marks)
print(score)

age,score,marks=map(float,input().split(','))  #comma separate values
print(age)
print(marks)
print(score)

#group of strings
name,subject=map(str,input("enter the details:").split(','))
print(name,subject)


#list of integer
ages=list(map(int,input("ENTER THE AGE").split(',')))
print(ages)

#identity operators--->these operators will help us to verify
#the identity of an object----->refer memory location
#is,is not--> id()
a=25
b=25
print(id(a))
print(id(b))
print(a is b)
print(id(12.5)
print(12.5 is 13.4)
      

a=[1,2,3]
b=a
#print(b)
#print(id(a))
#print(id(b))
#print(a is b)
c=[1,2,3]
print(a==c)
print(id(a))
print(id(c))
print(a is c) #as we refering with new object id is different
print( a is not c)

'''
#BITWISE OPERATORS:PERFORM BITWISE OPERATIONS-------->|
#&---->and,                                      <----| 
#^-->nor,
#|-->or

print(4)
print(5)
print(6)





































