from p3 import MYCLASS
m2=MYCLASS(30)
m2._meth()

#accesing the protected attributes in the another module 

print(m2._p)
print(MYCLASS._a)