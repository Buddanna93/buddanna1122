# # private attributes 

class MYCLASS:

    __a=10

    def __init__(self,p):
        self.__p=p
    
    def meth(self):
        print("i am method of the class")
        #accessing the private attributes inside the class
        print(self.__a)
        print(self.__p)


m1=MYCLASS(20)
m1.meth()
#accesing the private attributes out side the class

