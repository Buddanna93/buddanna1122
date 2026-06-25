#print(input("enter = ") + input("enter = "))
#n=int(input())
#match n:
#  case 1
      # print("super man")
  # case 2:
      # print("iron man")
   # case 3:
      #  print("don")
   # case 4:
       # print("miller")

# for value in range(1, 10, 1):
#    print(value)
# for value in range(1, 10,1):
#    print(value)
#for value in range(1, 10, 1):
   # print(value,end=" ");
    

#or value in range (1,100+1):
# print (value)

# for value in range (1,100,1):
#    print (value + 1)
    
# n = int(input())

# match n:
#    # case 1:
#         print("raghu")
#     case 2:
#         print("ramu")
#     case 3:
#         print("david")
#     case 4:
#         print("miller")
#     case _:
#         print("no match found")
# i=1
# while i<15:
#    i+=1
#    print(i, end =" ")
   
# for value in range (1,50):
#    print(value)
  
      
# l1=[10,20,30,40,50,60,70,80,90]
# print(l1)
# print(l1[1:4:1])
# print(l1[2:7:1])
# print(l1[1:6:2])
# print(l1[1:5])
# print(l1[:5])
# print(l1[::])
# print(l1[7:1:-1])
# print(l1[-8:-1:1])
# print(l1[::-1])
# print(l1[1:4:-8])




# # looping of list
# l1=[10,20,30,40,50]
# for i in l1:
#    print(i,end=" ")
 

#for i in range(len(l1)):
 #   print(l1[i],end=" ")

 
#for i in range(len(l1)-1,-1,-1):
 #   print (l1[i],end=" ")

#list .clear ()-> none
# l1=[10,20,30,40,50]
# l1.clear ()
# print(l1)

#tuple=(value1,value2,---valn)
#t1=(10,2.5,1+4j,'don', True)
#print(t1)
#print(type(t1))
#print(len(t1))

#list.copy() ->list
#l1=[10,20,30,40,50]S
#print(l1)
#l2=l1.copy()
#print(l2)
#l3=l2.copy()
#print(l3)

#list.count(value)->int
#l1=[10,20,30,40,50]
#print(l1)
#res=l1.count(10)
#print(res)
  
#list.sort()->none
# l1=[43,15,9,55,90,83,39]
# print(l1)
# l1.sort()
# print(l1)
# l2=[72,11,45,30,27,13,83,54]
# print(l2)
# l2.sort()
# print (l2)
 
#list.sort()->none
#l1=[49,20,62,12,32,74,90,40]
#print(l1)
#l1.sort(reverse=True)
#print(l1)

#list.sort()->none
#l1=['spider','king','don','willoms']
#print(l1)
#l1.sort(reverse=True)
#print(l1)
 
#list.sort()->none
#l1=['spider','king','don','willoms']
#print(l1)
#l1.reverse()
#print(l1)

#list.index(value,start:o,shop: size)->int(+ve)
#l1=[10,20,30,40,50,60,10,80]
#l1=l1.index(10)
#print(l1)
#l2=l1.index(10,)
#print(l2)

#list.append (object/value)-> none
#l1=[10,20,30,40]
#print()
#l1.append(1000)
#l1.append([1,2,3])
#l1.append('pspiders')
#print(l1)

#l1=[1,2,3,4,5,6,7,8,9,]
#print(l1)
#l1.append([10,20,30,40])
#l1.append('buddannayadav')
#print(l1)

#list.extend(iterable)->none
#l1=[10,20,30,40,50,60]
#print(l1)
#l1.extend([1,2,3])
#l1.extend('pspiders')
#print(l1)

#insert(index/values)-> none
#l1=[10,20,30,40,50]
#print(l1)
#l1.insert(-3,1000)
#print(l1)

#insert(index/values)->none
#l1=[10,20,30,40,50]
#print(l1)
#l1.insert(-1,1000)
#print(l1)

#list .pop(index:-1)->any
#l1=[10,20,30,40,50]
#print(l1)
#c1=l1.pop(1)
#print(l1,c1)

#set comprehension 
#s1={x for x in range(1,11)}
#print(s1)

# set comprehension 
# s1={l for l in range(0,12)}
# print (s1)
 
#list .pop(index:-1)->any
#l1=[10,20,30,40,50,60]
#print (l1)
#al=l1.pop(6)
#print(l1,al)
 
#list .pop(index:-1)->any
#l1=[10,20,30,40,50,60,70]
#print(l1)
#c1=l1.pop(6)
#rint(l1,c1)

#list repetation and comntatination
#l1=[1,2,3,4,5,6]
#l2=[10,20,30,40]
#l3=l1+l2
#print(l3)
#print(l1*2)

#l1=(1,2,3,4,5)
#l2=(10,20,30,40)
#print(l1+l2)
#print(l1*2)

#s1={1,2,3,4,5,6}
#s2={10,20,30}
#print(s1+s2)

#dictionaries
#d1={1:10,2:20,3:30,4:40,5:50}
#print(d1)
#print(type(d1))
#print(len(d1))

#dictionaries
# d1={1:10,2:20,3:30,'name':'sai','age':25}
# print(d1['name'])

#dictories are ordered collection
#l1={1:10,2:20,3:30,'name':'budda','age':23,'gender':'male'}
#print(l1['age'])

#dictories mutable collection
# l1={ 1:10,2:20,3:30,'name':'budda','age':20}
# print(l1)
# l1['name']='balu'
# print(l1)

# #looping dictionary
# d1={1:10,2:20,3:30,4:40,5:50,6:60}
# #cheking only keys 
# for i in d1:
#     print(i ,end=" ")


# print()
# res1=d1.values()
# print(res1)
# #cheking only values
# for i in d1.values():
#     print(i,end=" ")

# s="hello welcome to the clas "
# print (s.split())
# print(s.split(maxsplit=2))
# print(s.split('_'))
# print(s.split(':'))

# d1="iam buddanna yadav"
# d2=d1.split(" ", 2)
# print (d2)

# a=2.50
# print(a > 0)


# #nusted functions
# def fun():
#     print("welcome to function")
#     def inner_fun():
#            print("welcome to inner function")
#     inner_fun()
# fun()
    
# name = input("Enter your name: ")
# print("budda", name)



# age=20
# if age >=18:
#     print("my name is budda")
# else:
#     print("my goal is cricket")
 


# marks=34
# if marks >=35:
#     print("you passed the exam")
# else:
#     print("you fail the exam")

# marks = 45

# if marks <= 40:
#     print("You passed the exam ✅")
# else:
#     print("You failed the exam ❌")

# marks=50
# if marks >=40:
#     print("you are passed the exam")
# else:
#     print("you are failed the exam")


# number=5
# if number %2==0:
#     print("the number is even")
# else:
#     print("the number is odd")

# age=18
# if age >=18:
#     print("you are eligibile to vote")
# else:
#     print("you are not eligibe to vote")

# number =10
# if number >=0:
#     print("the number is positive")
# else:
#     print("the number is negative")

# marks=99
# if marks >=90:
#     print("grade:a+")
# elif marks >=70:
#     print("grade:a")
# elif marks >=50:
#     print("grade:b")
# else:
#     print("fail")


# name="budda"
# age=25
# height=5.7
# is_student = True
# print(name,age,height,is_student)






# #addition
# num1=float(input("enter the first number for addition:"))
# num2=float(input("enter the second number for addition:"))
# sum_result= num1+num2
# print(f"sum:{num1} + {num2} = {sum_result}")



# #division
# num3=float(input("enter the first number for dividend division: "))
# num4=float(input("enter the second number for divisor division: "))
# if num4==0:
#     print("error:division by zero is not allowed.")
# else:
#     div_result= num3 / num4
#     print(f"division:{num3}/{num4}={div_result}")




# #decorator
# def fun():
#     print("i am fun")
# fun()



# #nested function
# #function calling another function
# def fun():
#     print("hi i am func")
#     fun1()
#     print("bye i am function")
# def fun1():
#     print("i am function")
# fun()


# #nested function
# def fun():
#     print("i am fun")
#     def inner_fun():
#         print("i am inner function")
#     inner_fun()
#     print("end of fun")
# fun()



# #multi threading
# import time
# import threading
# start=time.time()
# def anything():
#     for i in range(5):
#         print("do anything")
#         time.sleep(1)
# def something():
#     for i in range(5):
#         print("something")
#         time.sleep(1)
# t1=threading.Thread(target=anything)
# t2=threading.Thread(target=something)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# end=time.time()
# print("total time take ->",end-start)




# #regular expression
# import re
# data="i am not in danger,i am the danger,noe say my name"
# res=re.search("danger",data)
# if res!=None:
#     print("match found")
# else:
#     print("match not found")




# #program to search for multiple pattern using re module
# import re
# data="i am not in danger,i am the danger,now say my name"
# patterns=['danger','name','say','budda']
# for pat in patterns:
#     print("searching for the patterns",pat)
#     res=re.search(pat,data)
#     if res!=None:
#        print("match found at",res.span())
#     else:
#        print("match not found")





# # #find all
# import re
# message="my name is budda,but you can call me like budda yadav,my nick name is buddanna"
# res=re.findall('budda',message)
# print(res)


# import re
# data="supercalifragilisticexpilalodicous"
# #res=re.search('supe[a-z][A-Z',data])
# #res=re.search('supe[a-z],[A-Z],[0-9]',data)
# res=re.search('supe[a-z]',data)
# if res!=None:
#     print("match found")
# else:
#     print("match not found")




# import re
# def multi_char_find(test_message,test_pattern):
#     for pat in test_pattern:
#         print("searching for pattern",pat)
#         print(re.findall(pat,test_message))
# test_message="aaaabbbbbbabababa......bababbaaaaabbbbbaababab...aaaa...babbbb"
# test_pattern=['a+']
# #test_pattern=['a*']
# #test_pattern=['ab']
# #test_pattern=['ab+']
# #test_pattern=['ab*']
# #test_pattern=['[ab]+']
# #test_pattern=['[ab]*']
# multi_char_find(test_message,test_pattern)



# # write a program using pyhton regular expression to check the given email is vaild or not
# import re
# email='budda@gmail.com'
# res=re.search('[a-zA-Z]+@[a-zA-Z]+\.com',email)
# if res!=None:
#     print("valid")
# else:
#     print("not valid")



# #write a program using pyhton regular expression to check the given email is vaild or not
# import re
# email='budda123@pyspiders.edu'
# res=re.search('[a-zA-Z0-9]+@[a-zA-Z]+.(com|edu)',email)
# if res!=None:
#     print("valid")
# else:
#     print("in valid")











# 1111
# class STUDENT:
#     institute_name="pyspiders"
#     institute_location="btm"
#     trainer_name="ishan"
#     room_no=101
#     class_timing="12:00 pm - 4:00 PM"
    
#     def __init__(self,name,age,gender,place,phno,yop,qualification):
#         self.name=name
#         self.age=age
#         self.gender=gender
#         self.place=place
#         self.phno=phno
#         self.yop=yop
#         self.qualification=qualification

#     def meth(self):
#         print(f"name:{self.name}")
#         print(f"age:{self.age}")
#         print(f"gender:{self.gender}")
#         print(f"place:{self.place}")
#         print(f"phno:{self.phno}")
#         print(f"yop:{self.yop}") 
#         print(f"qualification:{self.qualification}")

# s1=STUDENT("budda",22,"male","andhra",9234567889,2025,"b.tech")  
# print("student_1 details")
# s1.meth() 

# print()

# s1=STUDENT("don",22,"male","karnataka",8123456790,2026,"degree")
# print("student_2 details")
# s1.meth()


# class PARENT:
#      a=10

#      def __init__(self,p):
#           self.p=p
        
#      def meth(self):
#           print("i am the method 1")
#           print(f"p:{self.p}")

# class CHILD(PARENT):

#      b=10

#      def __init__(self, p,q):
#           super().__init__(p)
#           self.q=q   

#      def meth1(self):
#           self.meth()
#           print("i am meth2")
#           print(f"q:{self.q}")
# m1=CHILD(100,200)
# m1.meth1()


