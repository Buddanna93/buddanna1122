# #11111

# class Engine:
#     def start(self):
#         print("Engine started")

# class Car:
#     def __init__(self, engine):
#         self.engine = engine   # Aggregation

#     def drive(self):
#         self.engine.start()
#         print("Car is moving")

# # Create Engine separately
# eng = Engine()

# # Pass engine to car
# car = Car(eng)
# car.drive()


# # #22222
# class Battery:
#     def start(self):
#         print("battery is working ")
# class Mobile:
#     def __init__(self,battery):
#         self.battery=battery
    
#     def carge(self):
#         print("mobile is charge")
#         self.battery.start()

        
# b=Battery()
# m=Mobile(b) 
# m.carge()       

# import array as arr
# l1=arr.array("i",[1,1,1,2,3,3,4])
# count=1
# for i in range(1,len(l1)):
#     if l1[i] != l1[i-1]:
#         l1[count] = l1[i]
#         count +=1
# print(count)
# print(l1[:count])



# n=int(input("enter num: "))
# for n  in range(2,50):
#     for i in range(2,n):
#         if n%i==0:
#             break
#     else:
#         print(n)

# n=int(input("n: "))
# n1,n2,n3=0,1,1
# if n<=0:
#     print("not negative nem")
# elif n==1:
#     print(n1,end=" ")
# elif n==2:
#     print(n1,end=" ")
#     print(n2,end=" ")
# else:
#     print(n1,end=" ")
#     print(n2,end=" ")
#     print(n3,end=" ")
# for i in range(3,n):
#     r=n1+n2+n3
#     n1=n2
#     n2=n3
#     n3=r
#     print(r,end=" ")




# import array as arr
# l1=arr.array('i',[5,4,2,1,3])
# n=len(l1)
# for i in range(n):
#     for j in range(i+1,n):
#         if l1[i] > l1[j]:
#             l1[i],l1[j]=l1[j],l1[i]
# print(l1)


# class engine:
#     def start(self):
#      print("engine is ready")
# class car:
#    def __init__(self,engine):
#       self.engine=engine
    
#    def drive(self):
#       self.engine.start()
#       print("car is moving")
# eng=engine()
# ca=car(eng)
# ca.drive()




# class PARENT:
#     a=10

#     def __init__(self,p):
#         self.p=p
#     def meth1(self):
#         print("i am the parent class")
#         print(f"p:{self.p}")
#         print(f"a:{self.a}")

# class CHILD(PARENT):
#     b=20
    
#     def __init__(self, p,q):
#         super().__init__(p)
#         self.q=q
#     def meth2(self):
#         self.meth1()
#         print("i am the child class")
#         print(f"q:{self.q}")
#         print(f"a:{self.a}")
# s1=CHILD(100,200)
# s1.meth2()

import array as arr
l1=arr.array('i',[1,2,3,4,5])
total=0
count=0
for i in l1:
    total +=i
    count =1
    avg=total/count
print(avg)
