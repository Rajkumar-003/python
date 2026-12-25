#Float-->converting to int,complex,bool type...
value=10.01

A=(int(value))
print(type(A))
print(A)

B=complex(value)
print(type(B))
print(B)

C=bool(value)
print(type(C))
print(C)

#Bool-->converting to int,float,complex type...
value=0.005>0.0006

A=int(value)
print(type(A))
print(A)

B=float(value)
print(type(B))
print(B)

C=complex(value)
print(type(C))
print(C)

#Complex-->converting to int,float,bool type...
value=10+12j

A=int(value.real)
print(type(A))
print(A)

B=float(value.real)
print(type(B))
print(B)

C=bool(value.real)
print(type(C))
print(C)




















