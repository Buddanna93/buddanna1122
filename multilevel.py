# class GRANDPARENT:

#     a=10

#     def __init__(self,p):
#         self.p=p
    
#     def meth1(self):
#         print("iam a grandparent")
#         print(f"p:{self.p}")

# class PARENT(GRANDPARENT):
     
#      b=20

#      def __init__(self,p,q):
#          super().__init__(p)
#          self.q=q

#      def meth2(self):
#          self.meth1()
#          print("iam parentclass")
#          print(f"q:{self.q}")

# class CHILD(PARENT):

#     c=30

#     def __init__(self,p,q,r):
#         super().__init__(p,q)
#         self.r=r
    
#     def meth3(self):
#         self.meth2()
#         print("iam a child class")
#         print(f"r:{self.r}")

# s1=CHILD(100,200,300)
# s1.meth3()


# # #exaple:2
# class VEHICLE:

#     a=10

#     def __init__(self,p):
#         self.p=p

#     def start(self):
#         print("vehicle is start")
#         print(f"p:{self.p}")

# class CAR(VEHICLE):

#     b=20

#     def __init__(self,p,q):
#         super().__init__(p)
#         self.q=q
    
#     def driving(self):
#         self.start()
#         print("car is driving")
#         print(f"q:{self.q}")

# class elcectriccar(CAR):
    
#     c=30

#     def __init__(self,p,q,r):
#         super().__init__(p,q)
#         self.r=r
    
#     def charge(self):
#         self.driving()
#         print("electric car is charging")
#         print(f"r:{self.r}")

# obj=elcectriccar(100,200,300)
# obj.charge()




    
    






