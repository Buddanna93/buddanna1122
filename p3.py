# # protected arrtibutes

class MYCLASS:

    _a=10

    def __init__(self,p):
        self._p=p
    
    def _meth(self):
        print("i am the class method")
        #accesiing the protected attributes inside the class
        print(self._p)
        print(self._a)

m1=MYCLASS(20)
m1._meth()

#accesing the protected attributes out side the class 
print(m1._p)
print(MYCLASS._a)
