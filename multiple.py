# class p1:

#     a=10

#     def __init__(self,p):
#         self.p=p
    
#     def meth1(self):
#         print("i am a parent-1 class")
#         print(f"p:{self.p}")

# class p2:

#     b=20

#     def __init__(self,q):
#         self.q=q
    
#     def meth2(self):
#         print("i am a parent-2 class")
#         print(f"q:{self.q}")

# class child(p2,p1):

#     c=30

#     def __init__(self, p,q,r):
#         super().__init__(q)
#         p1.__init__(self,p)
#         self.r=r
    
#     def meth3(self):
#         self.meth1()
#         self.meth2()
#         print("i am a child class")
#         print(f"r:{self.r}")

# obj=child(100,200,300)
# obj.meth3()
     


# #example 2
# class CEMARA:

#     a=10

#     def __init__(self,p):
#         self.p=p

#     def take_photo(self):
#         print("taking a pthoto")
#         print(f"p:{self.p}")
    
# class CELL:

#     b=20

#     def __init__(self,q):
#         self.q=q
    
#     def call(self):
#         print("making a call")
#         print(f"q:{self.q}")
    
# class smartphones(CELL,CEMARA):

#     c=30

#     def __init__(self, p,q,r):
#         super().__init__(q)
#         CEMARA.__init__(self,p)
#         self.r=r 

#     def meth_c(self):
#         self.take_photo()
#         self.call()
#         print("i am a smartphone ")
#         print(f"r:{self.r}")


# obj=smartphones(100,200,300)
# obj.meth_c()


