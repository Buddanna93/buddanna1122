# # normal function:

# l1=[20,22,33,44,9,38]
# l2=[]
# for i in l1:
#     if i%2==0:
#         l2.append(i)
# print(l2)

# #user defined function:

# def is_even(num):
#     l2=[]
#     for i in num:
#        if i%2==0:
#           l2.append(i)
#     return l2
# res=is_even([20,22,33,44,9,38])
# print(res)

# #lamda function is best for the filter the programs:
# def is_even(n):
#     return n%2==0
# print(list(filter(is_even,[22,33,44,55,66])))


# #1.using the filter
# l1=[10,3,5,7,88,45,33]
# print(list(filter(lambda n:n%5==0,l1)))


# # #2.using the map
# l1=[2,4,6,8]
# print(list(map(lambda n:n*n,l1)))

# #3.using the reduce
# from functools import reduce  
# n=[1,2,3,4,5]
# print(reduce(lambda a,b:a*b ,n))

# #4.selecting by using filter
# movies=['rrr','og','bhahubali']
# letter=input("enter the letter: ")[0].lower()
# print(list(filter(lambda x:x.lower().startswith(letter),movies)))

# #5.convert int into str
# l1=[1,2,3,4]
# print(list(map(str,l1)))


# #6.multiplication l1 amd l2 by using the map:
# l1=[1,2,3,4]
# l2=[10,20,30,40]
# print(list(map(lambda x,y:x*y ,l1,l2)))


