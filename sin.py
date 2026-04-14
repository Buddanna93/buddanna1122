# class PARENT:

#     a=10

#     def meth1(self):
#         print("i am a parent class")
    
# class CHILD(PARENT):

#     b=20
    
#     def meth2(self):
#         print("i am a child class")

# # obj=PARENT()
# # obj.meth1()#i am a parent class
# # obj.meth2()#attribute error

# obj=CHILD()
# obj.meth2()
# obj.meth1()





# # # # # # using constructor___________________
# class PARENT:

#     a=10

#     def __init__(self,p):
#         self.p=p
     
#     def meth1(self):
#         print("i am a parent class")
#         print(f"p:{self.p}")

# class CHILD(PARENT):

#     b=20

#     def __init__(self, p,q):
#         super().__init__(p)
#         self.q=q
    
#     def meth2(self):
#         self.meth1()
#         print("i am a child class")
#         print(f"q:{self.q}")

# s1=CHILD(100,200)
# s1.meth2()






# class VEHICLE:

#     a=10

#     def __init__(self,p):
#         self.p=p

#     def ready(self):
#         print("vehicle is ready")
#         print(f"p:{self.p}")

# class STUDENT(VEHICLE):

#     b=20

#     def __init__(self,p,q):
#         super().__init__(p)
#         self.q=q

#     def start(self):
#         self.ready()
#         print("bike start")
#         print(f"q:{self.q}")
        
# s1=STUDENT(50,100)
# s1.start()



