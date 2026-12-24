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
"""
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

#Identifiers-->Names given to variables,functions,classes,modiles....
#They also follow the rules of variables

a,b,c="codegana",9,45
print(a,b,c)

d,c="codegana",43
print(d,c)
















