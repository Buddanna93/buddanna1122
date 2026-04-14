# class BEAN:

#     def __init__(self,a,b):
#         #private instance variables 
#         self.__a=a
#         self.__b=b
#     #public getter method for a
#     def get_a(self):
#         return self.__a
#     #public setter method for a
#     def set_a(self,a):
#         self.__a=a
#     #public getter method for b
#     def get_b(self):
#         return self.__b
#     #public setter method for b
#     def set_b(self,b):
#      self.__b=b

# s1=BEAN(10,20)
# print(s1.get_a())#10
# s1.set_a(90)
# print(s1.get_a())#90




# ## using property  function


# class MYCLASS:

#     def __init__(self,a,b):
#         #private instance variables
#         self.__a=a
#         self.__b=b
#     #public getter method for a
#     def get_a(self):
#         return self.__a
#     #public setter method for a
#     def set_a(self,a):
#         self.__a=a
#     #public getter method for b
#     def get_b(self):
#         return self.__b
#     #public setter method for b
#     def set_b(self,b):
#         self.__b=b
    
#     var_a=property(get_a,set_a)
#     var_b=property(get_b,set_b)

# s1=MYCLASS(10,20)
# print(s1.var_a)
# s1.set_a("PYTHON")
# print(s1.var_a)


