'''
NUMERIC DATATYPES ---> int,float,complex
boolean--> True/False

#boolean -->validations and checking cases
password=True
print(type(password))

#convert the above case-->other types--> int,float,complex
a= int(password)
print(a)
print(type(a))
b=float(password)
c=complex(password)
print(b,c)
d=bool(password)
print(d)
a=2+4.5+True+35+2+5j
print(a)
#int,float,bool,complex can perform arithematic operations
#print(2+3.5+True+35+2+5j)
print(2+3.5+True-35+2+5j)
print(True*45)
print(False*0+35)
#Follow BODMAS RULE--> Brackets,divisions,multipications,additions,substraction

#Sequence Types--->LISTS,STRINGS,FROZENSETS,TUPLES,MAPPING(dictonary)

#Sequence is based on colllection of objects(same/different)
#Lists--> a list is mutable,ordered,indexed,heterogenous sequence type
#we will enclose it in squaee braces, we separate by comas
SUBJECTS=['PYTHON',1.5,'MYSQL',1.2,'APTITUDE']
#print(SUBJECTS)
#print(type(SUBJECTS))
#print(len(SUBJECTS)) #len()which returns the no.of items in a collection
#print(SUBJECTS[0])#indexing sstarts at 0 and ends at len(obj)-1
#MUTABLE --> we caan modify the elements in the collectiom
#SUBJECTS[0]="FastAPI"
#print(SUBJECTS)

#TYPECASTING for above lists-->int,float,complex,bool

#a=int(SUBJECTS)
#print(a)
#b=float(SUBJECTS)
#c=complex(SUBJECTS)
ool(SUBJECTS)
print(d)
e=bool([])
print(e)


#Strings--->Sequnce of unicode chaaracters,where we use single,double
#Strings aea indexed, ordered immutable sequence
#name='codegnan'
#place='vizag'
#print(name)
#print(type(name))
#print(len(name))
#print(name[2])

a='4554'
print(int(a))
print(float(a))
print(bool(a))
print(int(4554))
c='12.45'
d=float(c)
e=[1,2,3]
f=str(e)
print(f)
#print(len(f))  #every char is mapping into index
'''

#tuples-->it is an indexed ordred immutables


































































