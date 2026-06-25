# class car:
#     def start(self):
#         print("car started")
# c=car()
# c.start()




# #creating a class example 
# class example:
#     a=10 #class variable
#     #defining an instancevariable p

# #creating a class person:
# class person:
#     def___init__(self,name,age):
#     self.name="budda"
#     self.age=25
#       self.radius=radius
#    def area(self):
#       return self.pi * self.radius *self.radius**2
# c1=circle(5)
# c2=circle(8)
# print(c1.area())
# print(c2.area())


# class petrol_car:
#    def __init__(self,tank_capacity,mileage,no_of_cylender): 
#          self.tank_capacity=tank_capacity
#          self.mileage=mileage
#          self.no_of_cylender=no_of_cylender

#    def petrol__car__info(self):
#       print("petrol mode details")
#       print(f"tank capacity:{self.tank_capacity}")
#       print(f"mileage:{self.mileage}")
#       print(f"no_of_cylender:{self.no_of_cylender}")

# c1=petrol_car(50,70,5)
# print(c1.petrol__car__info())



#  #hierarchical inheritance
# class one:
#     a=100
#     def __init__(self,p):
#         self.p=p
#     def meth1(self):
#         print("i am meth1")


# class circle:
#     pi=3.14
#     def __init__ (self,radius):
#         self.radius=radius
#     def length (self):
#         return self.pi*self.radius*self.radius**2
 
# c1=circle(6)
# c2=circle(8)
# print(c1.length())
# print(c2.length())


# print(len([1,2,3,"budda"]))



# def mul(a, b, c=1, d=1):
#     print(a *b * c* d)
# mul(2, 3)
# mul(2,3,5)
# mul(2,3,5,7)
    

# def square(n):     # here we are "building" a function
#     return n * n

# print(square(5))


 #polymorphism method over loading
# class one:
#      def meth(self):
#          print("i am meth")
#      def meth(self,a):
#          print(a)
#      def meth(self,a,b):
#         print(a,b)

# object=one()
# # object.meth()
# # object.meth(1)
# object.meth(1,2)


# #achiving method overloading
# class one:
#     def meth(self,*a):
#         print(a)
 
# obj=one()
# obj.meth()
# obj.meth(1)
# obj.meth(1,2)



# #method overriding
# class one:
#     def meth(self):
#         print("i am meth from one")
# class two(one):
#     def meth(self):
#         print("i am meth from two")

# obj=two()
# obj.meth()


# #looping of list
# l1=[10,20,30,40,50]
# for i in l1:
#     print(i,end=" ")
# print()
    
# class example:
#     def meth(self,*args):
#         print(args)

# obj=example()
# obj.meth(1,2,3)
# obj.meth("apple","bananna")


# class one:
#     def meth(self,*a):
#         print(a)
# obj=one()
# obj.meth()
# obj.meth(1)
# obj.meth(2)


# class one:
#     def meth(self):
#         print("i am meth from one")
# class two:
#     def meth(self):
#         print("i am meth two")
# obj=two()
# obj.meth()


# class one:
#     def meth(self):
#         print("i am meth1")
#     def meth(self,a):
#         print("i am meth2")
#     def meth(self,a,b):
#         print("a,b")
# obj=one() 
# obj.meth()
# obj.meth(1)
# obj.meth(1,2)



# class one:
#     def meth(self,*a):
#         print(a)
# obj=one()
# obj.meth()
# obj.meth(1)
# obj.meth(1,2)

# class one:
#     def meth(self):
#         print("i am meth one")
# class two(one):
#     def meth(self):
#         print("i am meth two")

# obj=two()
# obj.meth()


# #method overriding
# class animal:
#     def sound(self):
#         print("animal makes different sounds")

# class dog:
#     def sound(self):
#         print("dog barks")

# #create a objects 
# a=animal()
# b=dog()

# a.sound()
# b.sound()



# #achive method overloading 
# class meth:
#     def add(self,*numbers):
#         total=0
#         for n in numbers:
#             total +=n
#         return total 
        
# obj =meth()
# print(obj.add(5))
# print(obj.add(5,10))
# print(obj.add(5,10,20))
# print(obj.add(7))



# # #method overriding
# class Test:
#     def greet(self, name=None):
#         if name:
#             print("hello",name)
#         else:
#             print("hello")

# obj=Test()
# obj.greet("buddanna")
# obj.greet()



# #agregation
# class college:
#    def __init__(self,student):
#       self.college_name='vit'
#       self.pin=517247
#       self.location='banglore'
#       self.student=student
# def show__college__details(self):
#     print(f,"colleg name:{self.college_name}")
#     print(f"pin:{self.pin}")
#     print(f"location:{self.location}")
#     print("-----student details------")
#     self.student.student_details()

# class student:
#     def __init__(self,name,id,branch,batch):
#         self.name=name
#         self.id=id
#         self.branch=branch
#         self.batch=batch
#     def student_details(self):
#         print(f"name:{self.name}")
#         print(f"id:{self.id}")
#         print(f"branch:{self.branch}")
#         print(f"batch:{self.batch}")

# #student object
# s1=('buddanna',1,'cs',2025)

# #college object
# c1=college(s1)
# c1.show_college_details()


        
# # College class
# class College:
#     def __init__(self, student):   # College HAS a Student
#         self.college_name = "VIT"
#         self.pin = 517247
#         self.location = "Bangalore"
#         self.student = student     # aggregation

#     def show_college_details(self):
#         print(f"College name: {self.college_name}")
#         print(f"Pin: {self.pin}")
#         print(f"Location: {self.location}")
#         print("----- Student Details -----")
#         self.student.student_details()  # delegate to student object


# # Student class
# class Student:
#     def __init__(self, name, id, branch, batch):
#         self.name = name
#         self.id = id
#         self.branch = branch
#         self.batch = batch

#     def student_details(self):
#         print(f"Name: {self.name}")
#         print(f"ID: {self.id}")
#         print(f"Branch: {self.branch}")
#         print(f"Batch: {self.batch}")

# class college:
#     def __init__(self,student):
#         self.college_name="vit"
#         self.pin=517247
#         self.location="banglore"
#         self.student= student
#     def show_college_details(self):
#         print(f"college name: {self.college_name}")
#         print(f"pin: {self.pin}")
#         print(f"location: {self.location}")
#         print("---student details---")
#         self.student.student_details()


# # Create Student object
# s1 = Student("Buddanna", 1, "CS", 2025)

# # Create College object (Aggregation: College HAS Student)
# c1 = college(s1)

# # Show college and student details
# c1.show_college_details()


# class Person:
#     def __init__(self, name, age):
#         # instance variables
#         self.name = "budda"
#         self.age = 25   
# p1 = Person("budda",25)
# p2 = Person("ram",30)

# print(p1.name, p1.age)
# print(p2.name, p2.age)    






# class Circle:
#     pi = 3.14   # class variable
    
#     def __init__(self, radius):   # constructor
#         self.radius = radius
    
#     def area(self):   # method
#         return Circle.pi * (self.radius ** 2)

# # create object
# c1 = Circle(5)

# # call method
# print(c1.area())



# #oops class
# class Studentreport:
#    def __init__(self,maths,physics,chemistry,science,english):
#       self.maths=maths
#       self.physics=physics
#       self.chemistry=chemistry
#       self.science=science
#       self.english=english
#    def totalmarks(self):
#        return self.maths+self.physics+self.chemistry+self.science+self.english
# budda = Studentreport(90, 45, 15, 37, 86)
# print(budda.totalmarks())
      
 

# class vehicle:
#    def __init__(self,colour,numberoftires,cost):
#       self.colour = colour
#       self.numberoftires = numberoftires
#       self.cost=cost
#    def totalvehicle(self):
#       return f"colour:{self.colour}, tires: {self.numberoftires}, cost: {self.cost}"

# car = vehicle("black", 4, 45000)
# print(car. totalvehicle())



# class Vehicle:
#     def __init__(self, colour, numberoftires, cost):
#         self.colour = colour
#         self.numberoftires = numberoftires
#         self.cost = cost

#     def totalvehicle(self):
#         return f"Colour: {self.colour}, Tires: {self.numberoftires}, Cost: {self.cost}"

# car = Vehicle("Red", 4, 500000)
# print(car.totalvehicle())


# #opps class circle
# class circle:
#    pi=3.14
#    def __init__(self,radius):



# class car():
#     def start(self,name):
#         self.name=name

# obj=car()
# obj.start("car started")
# print(obj.name)
    

# class car():
#     def start(self)
# obj=car()
# obj.start("car started")
# print(obj)



# class car():
#     def start(self):
#         print("car started")
# obj=car()
# obj.start()




# poornima mam class by oops(Encapsulations):::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::


# class student:

#     institute_name="pyspiders"
#     institute_loc="btm"
#     trainer="ishan"
#     class_timing="2:30-4:30"
#     room_no="001"

#     def __init__(self,name,age,gender,mobile_no,yop,qual):
#         self.name=name
#         self.age=age
#         self.gender=gender
#         self.mobile_no=mobile_no
#         self.yop=yop
#         self.qual=qual
#     def student_details(self):
#         print(f"name:{self.name}")
#         print(f"age:{self.age}")
#         print(f"gender:{self.gender}")
#         print(f"mobile_no:{self.mobile_no}")
#         print(f"yop:{self.yop}")
#         print(f"qual:{self.qual}")
#         print(f"institute_name:{self.institute_name}")

# s1=student("budda",23,"male",9999999999,2025,"b.tech")
# print("student-1 details: ")
# s1.student_details()
# print()

# s2=student("rrrr",22,"female",9922334455,2026,"bsc")
# print("student-2 details: ")
# s2.student_details()







# class EMPLOYEE:

#     company="IBM"
#     company_loc="Bengaluru"
#     timing="10:00 AM - 6:00 PM"
#     working_days= 5
#     pf_perecentage=12

#     def __init__(self,name,salary,email,Employee_id,role):
#         self.name=name
#         self.salary=salary
#         self.email=email
#         self.employee_id=Employee_id
#         self.role=role
#     def employee_details(self):
#         print(f"name:{self.name}")
#         print(f"salary:{self.salary}")
#         print(f"email:{self.email}")
#         print(f"employee_id:{self.employee_id}")
#         print(f"role:{self.role}")
#         print(f"company:{self.company}")

# s1=EMPLOYEE("Narayana Murthy",30000,"narayana@1234",1,"python developer")
# print("Employe_1 details: ")
# s1.employee_details()
# print()
# s2=EMPLOYEE("Sathya Nadella",20000,"sathya@1133",2,"java developer")
# print("Employee_2 details: ")
# s2.employee_details()
# print()
# s3=EMPLOYEE("sunder pichai",25000,"sunder@1122",3,"data analyst")
# print("Employee_3 Details: ")
# s3.employee_details()




# class Doctor:

#     Hospital="Appollo Hospital"
#     location="Banglore"
#     Doctor_name="sreelela"
#     open_timing="9:00 AM - 10:PM"
#     Hospital_Contact=9999999999

#     def __init__(self,name,specialization,experience,gender,qual):
#         self.name=name
#         self.specialization=specialization
#         self.experience=experience
#         self.gender=gender
#         self.qual=qual
#     def Doctor_details(self):
#         print(f"name:{self.name}")
#         print(f"specialization:{self.specialization}")
#         print(f"experience:{self.experience}")
#         print(f"gender:{self.gender}")
#         print(f"qual:{self.qual}")
#         print(f"hospital:{self.Hospital}")

# s1=Doctor("budda","teeth deoctor",3,"male","MBBS")
# s1.Doctor_details()




# class car:

#     company="toyato"
#     wheels=4
#     engine_type="desel"
#     seater=5
#     rating= "5 star"
#     country="japan"
#     warenty=3
#     tank_capacity=45

#     def __init__(self,name,colour,car_no,price,model,milage):
#         self.name=name
#         self.colour=colour
#         self.car_no=car_no
#         self.price=price
#         self.model=model
#         self.milage=milage
#     def car_details(self):
#         print(f"name:{self.name}")
#         print(f"colour:{self.colour}")
#         print(f"car_no:{self.car_no}")
#         print(f"price:{self.price}")
#         print(f"model:{self.model}")
#         print(f"milage:{self.milage}")

# s1=car("Fortuner","black",1122,500000,2009,10)
# print("car_1 Deteils")
# s1.car_details()
# print()

# s2=car("innova","silver",1234,250000,2018,17)
# print("car_2 Details")
# s2.car_details()




# class Bankaccount:

#     def __init__(self,balance):
#         self._balance=balance

#     def deposit(self,ammount):
#         self._balance +=ammount

#     def get_balance(self):
#         return self._balance

# s1=Bankaccount(500)
# s1.deposit(200)
# print(s1.get_balance())



# class Student:

#     def __init__(self,name,marks):
#         self.name=name
#         self._marks=marks

#     def add_marks(self,extra):
#         if extra > 0:
#             self._marks +=extra
    
#     def get_marks(self):
#         return self._marks
    
# s1=Student("budda",50)
# print(s1.get_marks())

# s1.add_marks(20)
# print(s1.get_marks())


class Engine:
    def start(self):
        print("Engine started")

class Car:
    def __init__(self, engine):
        self.engine = engine   # Aggregation

    def drive(self):
        self.engine.start()
        print("Car is moving")

# Create Engine separately
eng = Engine()

# Pass engine to car
car = Car(eng)
car.drive()