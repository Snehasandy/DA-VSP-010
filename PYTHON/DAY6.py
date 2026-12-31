#EVERY BUILTIN DATATTYPES IS A BUILTIN FUNCTION
#sETS,FROZENSETS AND MAPPING (DICTIONARY's)
#SETS------> A SET IS A UNIQUE COLLECTION OF SIMILAR OR DISIMILAR ELEMENTS
#WE USE SET() TO CREATE A SET... WHEN WE START INSERTING THE ELEMENTS-->{}
#BY SEPARATING COMMAS. A SET IS AN UNORDERD CollECTION,MUTABLE,UNINDEXED
''''

data=set()
print(data)
print(len(data))
print(type(data))
data=set([1,2,3,4,5,2,3,4])
print(data)
print(len(data))
subjects={'python','aptitude','MySQL'}
print(subjects)
print(type(subjects))
#typecasting------------>set------->int,float,bool,str,list,tuple...
#b=int(data)
c=bool(data)
d=str(complex(float(int(bool(set())))))
print(d)
print(type(d))



f=list({1,4,5,6,4,5,7,8,-1,0,-9})
print(f)
print(len(f))
g=tuple({1,4,5,6,4,5})
print(g)
print(len(g))
h=str({1,3,4,5,8})
print(h)
print(len(h))


#FROZENSET-->frozensetd are immutable,unindexed,unorderd,unique values
g=frozenset((1,2,3,4,5,6,7,8))
print(g)
print=(type(g))
print=(len(g))
#typrcaasting of a frozenset------>bool,str,set,list,tuple....
b=set(g)
print=(b)
print=(type(b))

#mapping objects(dictionaries)----------->ordered,mutablecollection,we have
#key-value pairs
#values can be duplicates


user={'id':'CGVI0314',
      'name':'killamsetti',
      'batch':'DA-VSP-010',
      'place':'vizag',
      'age':'22',
      'college':'GVP'}
print(user)

print(len(user))
print(user['name'],user['college'])

#typecasting for dictionaries->bool,str,set,list,frozenset,tuple...........

'''
#comments---->singleline comments->#
#multi line comments (doc strings)->triple single quotes


#operators-------> operators perform operations over operands
#arithmetic operators----------->+,-,*,/(FLOAT DIVISION),//(FLOORING DIVISION),%(MODULUS),**(EXPONENTIALS)
#comparison operators (relational operators)
#assignment operators
#logical operqators---------->and, or ,not
#identity operators---------->is,is not
#membership operators-------->in,not in
#bitwise operators


price=44
quantity=2
print(price*quantity)
print(price/2)#RESULT IS ALWAYS FLOAT
print(price//2)#RETURN RESULT IN INTEGER
print(price%2)#RETURNS REMAINDER
print(price**2)#RETURNS 













































