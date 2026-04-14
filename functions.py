# def greet(name):
#     return "Hello " ,name
# print(greet("Buddanna"))



# def area_of_cicle(radius):
#    return 3.14* radius* radius
# print(area_of_cicle(5))



# def add(a,b):
#     return a+b
# print(add(10,20))


# def add(a,b):
#     return(a+b)
# res=add(10,20)
# print(res)





# def add(a,b):
#     return(a+b)
# def sqare(x):
#     return(x*x)
# res =sqare(add(10,20))
# print(res) 


# def add(a,b):
#     return a+b
# res=add(10,20)
# print(res)


# def get_name(name):
#     print("i am yadav",name)
# get_name("budda")


# def get_num():
#     return 20
# print(get_num())

# def good_morning():
#     print("hello goodmorning")
# good_morning()




# # 1.Write a function to print “Hello Python”.
# def get_name():
#     print("Hello Python")

# get_name()


# # 2.Write a function that takes two numbers and prints their sum.
# def add(a,b):
#     return a+b
# res=add(10,20)
# print(res)

# # 3.Write a function that takes a number and returns its square.
# def sqare(a):
#     return(a*a)
# res=sqare(5)
# print(res)

# # 4.Write a function without parameters that returns 10.
# def number():
#     return(10)
# print(number())


# # # 5.Write a function that takes a name and prints a welcome message.
# def welcome(name):
#     print("welcome",name)
# welcome("budda")

# # 6.Write a function to find the sum of two numbers and return the result.
# def add(a,b):
#     return(a+b)
# res=add(10,20)
# print(res)

# # 7.Write a function to find the maximum of two numbers.
# def find_max(a,b):
#     if a>b:
#         print(a)
#     else:
#         print(b)
# find_max(10,20)

# # 8. Write a function to check whether a number is even or odd.
# def number(a):
#     if a%2==0:
#         return "even"
#     else:
#         return "odd"
# print(number(5))

# # 9.Write a function that returns the factorial of a number.
# def fact(n):
#     res=1
#     for i in range(1,n+1):
#         res=res*i
#     return res
# res=fact(5)
# print(res)



# # 10.Write a function to calculate simple interest.
# def simple_interest(a,b,c):
#     n=(a*b*c)/100
#     return n
# res=(simple_interest(1000,2,10))
# print(res)


# # 11.Write a function that takes a list and returns the sum of elements.
# def elements(l1):
#     res=0
#     for i in l1:
#         res=res+i
#     return res
# res=elements([1,2,3,4,5])
# print(res)


# # 12.Write a function to count how many times a number appears in a list.
# def count_number(l1,n):
#     count=0
#     for i in l1:
#         if i==n:
#             count+=1
#     return count
# res=count_number([10,20,30,10,40,10],10)
# print(res)



# # 13.Write a function to find the largest element in a list.
# def elemnt(l1):
#     largest=l1[0]
#     for i in l1:
#         if i>largest:
#          largest=i
#     return largest
# res=elemnt([12,22,4,7,88,45,10])
# print(res)
 


# # 14.Write a function to reverse a list.
# def reverse(l1):
#     return l1[::-1]
# res=reverse([10,20,30,40,50])
# print(res)


# # 15.Write a function to check whether a number exists in a list.
# def number(l1):
#     return 30 in l1
# res=number([10,20,30,40,50])
# print(res)

# # 16.Write an example for a function with parameters and return value.
# def multiply(a,b):
#     return a*b
# res=multiply(2,3)
# print(res)


# # 17.Write an example for a function without parameters and without return value.
# def add():
#     print("i am buddanna")
# add()

# # 18.What is the difference between print() and return()?
# def add(a,b):
#     print(a+b)
# res=add(10,20)
# print(res)



# #19. Recursive function to find factorial
# def factorial(n):
#     if n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# res=factorial(5)
# print(res)

# # 20.Write a function that returns both sum and average of two numbers.
# def numbers(a,b):
#     total=a+b
#     average=total/2
#     return total,average
# res=numbers(10,20)
# print(res)


# # 21.Write a function to check whether a string is a palindrome.
# def is_pallindrom(s):
#     return s==s[::-1]
# res=is_pallindrom("madam")
# print(res)

# 22.Write a function that accepts a list and returns a new list of even numbers.
# def give_even_num(l1):
#     even=[]
#     for i in l1:
#         if i%2==0:
#             even.append(i)
#     return even
# res=give_even_num([5,10,15,20,25,30,35,40])
# print(res)
    

# l1=[10,20,30,35,40]
# even=[]
# odd=[]
# for i in l1:
#     if i%2==0:
#         even.append(i)
#     else:
#         odd.append(i)
# print("even:",even)
# print("odd:",odd)



# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
# Example 2:



##arguments five types 

# #1.psotional argument
# def add(a,b):
#     print(a+b)
# add(10,20)

# ##2.keyword argument
# def add(a,b):
#     print(a+b)
# add(b=20,a=10)

## 3.default argument
# def greet(name="user"):
#     print("hello",name)
# greet()
# greet("buddanna")

# ##4.variable length argument(*args)
# def total(*args):
#     print(args)
# total(10,20,30)

# ##5.variable lenth keyword argument(**kwargs)
# def details(**kwargs):
#     print(kwargs)
# details(name="buddanna",age=22)

