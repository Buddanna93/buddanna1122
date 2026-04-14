class VEHICLE:

    a=10

    def __init__(self,p):
        self.p=p
    
    def start(self):
        print("vehicle is starting ")
        print(f"p.{self.p}")
    

class bike(VEHICLE):
     b=20

     def __init__(self, p,q):
         super().__init__(p)
         self.q=q

     def bike_type(self):
         print("bike has two weels")
         print(f"q.{self.q}")


class car(VEHICLE):
    
    c=30

    def __init__(self, p,q,r):
        super().__init__(p)
        self.q=q
        self.r=r

    def car_type(self):
        print("car has a four weels ")
        print(f"r.{self.r}")

obj=car(100,200,300)
obj.car_type()

    

obj=bike(100,200)
obj.bike_type()
