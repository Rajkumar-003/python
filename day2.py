"""
Tokens --> Token are the building blocks for a Script..
Kewords,Literals,Identifiers,punctuators,Variables,Operators...
Kewords -->Kewords are the reserved words in python
There are 35 kewords in python,which have their own meaning..
if,else,for,while,True,False,None etc..
All keywords are lowercase except True,False,None..

Variables-->It is a Storage Placeholder.It is a namedmemorylocation..
Which holds the value..
we can even use underscore as a variable,we can start with uppercase,lowercase
but we  cannot start with a number,symbol,we also cannot have spaces in between

name = "rajkumar"
place = "Vizag"
batch ="DA-10"
age=8
print(name)
print(age)
#print(pavan # it raises Syntax Error as We didnot close the brace
print(place)
#1batch="DA" # u can't use symbols
#^$da="data"
email_id="rajkumar@gmail.com"# we use underscore to combaie multiple wpro
print(email_id)
_= 5 # underscore as a temp variable
print(_)
#True= 45 # we can't use keywords as variables names

#mutiassignment of variables
a=10
a,b=15,'codegnan'
print(a)
print(b)
#a,b=10,4,'poll'# valueErros
a,b=b,a
print(a,b)
a,b,c,d=3.1,0.5,'codegnan',True
print(d)
#a,b,c,d=3.1,0.5,'codegnan',true # raises NameError
#print(d)

#day3
#Identifiers-->Names given to variables,functions,classes,modiles....
#They also follow the rules of variables

#literals,punctuatirs,operators...

#literals -->these are the constants assigned to a variables
name="codegnan"
age =9
price=45.54
validation=True
print(price)
print(type(price))#returns the data type of an object
print(type(validation))

#Punctuators  -->they help us storing data -->[],(),{}
#[] -->Lists,() -->tuples,{}-->dictinaries and sets

#operatiors -->Operators perform operations over operands
#+,-,*,/,**,%(modulus),//
price=1250
discount=0.10
tax=0.05
bill=(price-(price*discount))
final_bill=bill+(bill*tax)
print(final_bill)


#datatypes-->Built-in datatypes-->Numeric datatypes,boolean datatype
#None type,sequences(collections)-->strings,lits,Tuples,sets,Dictionaries
#(mapping)
#python by default allows type(implicit)

#Numeric -->int,flot,complex
#integer -->fixed quantities 0-9 -->base10

age=23
print(age)
print(type(age))

#float --> discount,prices,temp,pressure,humidity...
discount=0.5
tempurature=33.5
pressure=1.56
rainfall=12.5
print(rainfalll)
print(type(rainfall))

i4=23
data=2+i4 # to avoid name Error
print(data)
#complex --> real and imaginary
#so i is not needed we use j
data =2+3j
print(data)
print(type(data))

"""
#boolean -->Validations True/False
valid=True
print(valid)
print(type(valid))

#Typecasting -->Converting one type to another type
#int -->float,complex,bool
#Every built-in datatype is a built-in function...

age = 9
b=float(age)
print(b)
print(type(b))
c=float()
print(c)
d=complex(age)#converting to complex type..
print(d)
e = bool(age) #bool(anything)-->True,bool(nothing)-->False
print(e)
print(type(e))















