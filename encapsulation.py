# class STUDENT:

#     institute_name="codnest"
#     institute_loc="btm"
#     trainier_name="budda"
#     room_no="G-101"
#     class_timing="2:30 pm - 4:30pm"

#     def __init__(self,name,age,gender,ph_no,place,yop,qualification):

#         self.name=name
#         self.age=age
#         self.gender=gender
#         self.ph_no=ph_no
#         self.place=place
#         self.yop=yop
#         self.qualification=qualification

#     def student_info(self):
#         print(f"name:{self.name}")
#         print(f"age:{self.age}")
#         print(f"gender:{self.gender}")
#         print(f"ph_no:{self.ph_no}")
#         print(f"place:{self.place}")
#         print(f"yop:{self.yop}")
#         print(f"qualification:{self.qualification}")
#         print(f"institute_name:{self.institute_name}")
#         print(f"institute_loc:{self.institute_loc}")
#         print(f"trainier_name:{self.trainier_name}")
#         print(f"room_no:{self.room_no}")
#         print(f"class_timing:{self.class_timing}")

# s1=STUDENT("Bhai",22,"male",9876543210,"hyderabad",2025,"B.tech")
# print("student-1 details")
# s1.student_info()
# print()
# s2=STUDENT("Rukku",22,"female",9234567890,"banglore",2026,"degree")
# print("student-2 details")
# s2.student_info()
# print()
# s3=STUDENT("Ironman",23,"male",9012345678,"chennai",2024,"degree")
# print("student-3 details")
# s3.student_info()


class PARENT:

    a=10

    def __init__(self,p):
        self.p=p
     
    def meth1(self):
        print("i am a parent class")
        print(f"p:{self.p}")

class CHILD(PARENT):

    b=20

    def __init__(self, p,q):
        super().__init__(p)
        self.q=q
    
    def meth2(self):
        self.meth1()
        print("i am a child class")
        print(f"q:{self.q}")

s1=CHILD(100,200)
s1.meth2()


