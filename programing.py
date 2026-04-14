# a=int(input('a: '))
# b=int(input('b: '))
# c=int(input('c: '))
# print(f'before swap\na:{a}\tb:{b}\tc:{c}')
# a,b,c=c,a,b
# print(f'before swap\na:{a}\tb:{b}\tc:{c}')
# ______________________________________________________________________________
# #write a program to check enter number even or odd
# n=int(input('n: '))
# if n%2==0:
#     print(f'{n} is even')
# else:
#     print(f'{n} is odd')
# ___________________________________________________________________________
# #pattern 1  rows
# row=int(input("row: "))
# col=int(input("col: "))
# val=ord('A')
# for i in range(row):
#     for j in range(col):
#         print(chr(val),end=" ")
#     print()
#     val+=1
#     if val>ord('Z'):
#        val=ord('A')
    
# ___________________________________________________________________________
# #pattern 2  columns
# row=int(input("row: "))
# col=int(input("col: ")) 
# for i in range(row):
#     val=ord('A')
#     for j in range(col):
#         print(chr(val),end=" ")
#         val+=1
#         if val>ord('Z'):
#             val=ord('A')
#     print()
# _________________________________________________________________________________

# #pattern 3 rows
# row=int(input("row: "))
# col=int(input("col: "))
# val=ord('A')+row-1
# for i in range(row):
#     for j in range(col):
#         print(chr(val),end=" ")
#     print()
#     val-=1
# ______________________________________________________________________________________

# #triangle both numbers and values 1
# row=int(input("row: "))
# col=int(input("col: "))
# val=1
# for i in range(row):
#     for j in range(col):
#         if i%2==0:
#             print(val,end=" ")
#         else:
#             print("*",end=" ")
#     print()
#     if i%2==0:
#      val+=1

# ________________________________________________________________________
# # colum#3
# row=int(input("row: "))
# col=int(input("col: "))
# for i in range(row):
#     val=1
#     for j in range(col):
#         if j%2==0:
#             print(val,end=" ")
#             val+=1
#         else:
#             print("*",end=" ")
#     print()
 
# ____________________________________________________________________

# row=int(input("rows: "))
# col=int(input("col: "))
# val=1
# for i in range(row):
#     for j in range(col):
#         if i%2==0:
#             print(val,end=" ")
#         else:
#             print("*",end=" ")
#     print()
#     if i%2==0:
#         val +=1    
# ___________________________________________________________________

# #23/10/25
# n=int(input("n:"))
# for i in range(n):
#     for j in range(n):
#         if i>=j:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# _______________________________________________________________________
# #1
# n=int(input("n: "))
# val=1
# for i in range(n):
#     for j in range(n):
#         if i>=j:
#             print(val,end=" ")
#         else:
#             print(" ",end=" ")
#     print()
#     val+=1
  
# ___________________________________________________________________________

# #2
# n=int(input("n: "))
# for i in range(n):
#     val=1
#     for j in range(n):
#         if i>=j:
#             print(val,end=" ")
#             val+=1
#         else:
#             print(" ",end=" ")
            
#     print()

# _____________________________________________________________________

# #3
# n=int(input("n:"))
# val=1
# for i in range(n):
#     for j in range(n):
#         if i>=j:
#             print(val,end=" ")
#             val+=1
#             if val>9:
#                 val=1
#         else:
#             print(" ",end=" ")
#     print()
#  ________________________________________________________________________
# n=int(input("n:"))
# val=1
# for i in range(n):
#     for j in range(n):
#         if i==j:
#             if i%2==0:
#                 print(val,end=" ")
#                 val+=1
#             else:
#                 print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# #out put 
# n:4
# 1
#   *
#     2
#       *



# ___________________________________________________________________________
# #method 1
# n=int(input("n: "))
# str=1
# spc=n-1
# for i in range(n):
#     for j in range(spc):
#         print(" ",end=" ")
#     for k in range(str):
#         print("*",end=" ")
#     print()
#     spc-=1
#     str+=2


'''short form  2''' 
# n=int(input("n: "))
# for i in range(n):
#     for j in range(n-1-i):
#         print(" ",end=" ")
#     for k in range(2*i+1):
#         print("*",end=" ")
#     print()


'''short form 3''' 
# n=int(input("n: "))
# for i in range(n):
#     print(" "*(n-1-i)+"* "*(2*i+1))
# _____________________________________________________________________
# #febiono numbers
# n = 8
# if n<=1:
#     print(n)
# else:
#     fib1 = 0
#     fib2 = 1
#     for i in range(2,n+1):
#         fib3 = fib2 + fib1
#         fib1 = fib2
#         fib2 = fib3
#     print(fib3)
# _______________________________________________________________________
# square = []
# for i in range(1,6):
#     square.append(i*i)
# print(square)
# ______________________________________________________________________
# n=int(input("n: "))
# for i in range(n):
#     for j in range(n):
#         if i==0 or i==n-1 or j==2:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# ________________________________________________________________

# # method 1
# n=int(input("n: "))
# spc=0
# str=2*n-1
# for i in range(n):
#     for j in range(spc):
#         print(" ",end=" ")
#     for k in range(str):
#         print("*",end=" ")
#     print()
#     spc+=1
#     str-=2


''' short forms 2'''
# n=int(input("n: "))
# for i in range(n):
#     print("  "*i+"* "*(2*(n-i)-1))

# _____________________________________________________________
# n=int(input("n: "))
# for i in range(n):
#     print(" "*(n-i),end=" ")
#     val=1
#     for j in range(i+1):
#         print(val,end=" ")
#         val=val*(i-j)//(j+1)
#     print()
# _________________________________________________________________________
# n=int(input("n: "))
# for i in range(n):
#     for j in range(2*n-1):
#         if i+j==n-1 or j-i==n-1 or i==n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# __________________________________________________________________________
# n=int(input("n: "))
# for i in range(n):
#     for j in range(n):
#         if i==0 or j==0 or i==n-1 or j==n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# __________________________________________________________________________
#  #29
# num=int(input("n: "))
# temp=num
# res=0
# while num !=0:
#     rem=num%10
#     res=res+rem**3
#     num=num//10

# if res==temp:
#     print("amstrong number")
# else:
#     print("not a amstrong number")
# __________________________________________________________
#  #write aprogram to check the given number is strong number are not ?
# n=145
# temp=n
# res=0
# while n !=0:
#     rem = n % 10
#     fact = 1
#     for i in range(1,rem+1):
#         fact = fact * i
#     res= res + fact
#     n = n // 10
# if temp == res:
#     print("strong number")
# else:
#     print("not a strong number")
# ______________________________________________________________
# #program to check given number is a perfect number are not perfect number means the sum of all its factors excuding the number it self is equal to the given number
# n=int(input("enter the number: "))
# res=0
# for i in range(1,n):
#     if n%i==0:
#         res=res+i
# if res==n:
#     print("perfect number")
# else:
#     print("not a perfect number")
# _____________________________________________________________
# n=8261543
# res=0
# while n!=0:
#     rem=n%10
#     res=res+rem
#     n=n//10
# print(res)
# _____________________________________________
#program to check given number is smith number are not

# _______________
# #write a program to print the series upto nth val
# #4/25
# n=int(input("enter a num: "))
# for i in range(1,n+1):
#    if i%2==0:
#       print(i-1,end=" ")
#    else:
#       print(1+1,end=" ")

# ___________________________________
# n=int(input("n: "))
# for i in range(1,n+1):
#     if i%2==0:
#         print(i-1,end=" ")
#     else:
#         print(i+1,end=" ")

# __________________________________________
# n=int(input("n: "))
# for i in range (1,n+1):
#     if i%2==0:
#         print(i**2,end=" ")
#     else:
#         print(i**3,end=" ")

# ______________________________________
# n=int(input("n: "))
# val=1
# for i in range(n):
#     print(val,end=" ")
#     val +=3
# print()
# _________________________________________

# n=int(input("n: "))
# val=5
# for i in range(n):
#     print(val,end=" ")
#     val *=2  
# _______________________________________________
# # print the numbers 10 1 9 2 8 3 7 4 6 5 5 6 4 7 3 8 2 9 1 10
# n=10
# n1=10
# n2=1
# for i in range(n):
#     print(n1,end=" ")
#     print(n2,end=" ")
#     n1-=1
#     n2+=1
# _____________________________________
# def add():
#     return 10 + 20

# num=add()   # function called
# print(num)
# _____________________________________________
# #write a program the pattern using user input string and the integer ?
# n=int(input("enter the num: "))
# s1="budda"
# val=0
# if n>2:
#     for rows in range(n):
#         for col in range(n):
#             print(s1[val],end=" ")
#             val+=1
#             if val==len(s1):
#                 val=0
#         print()
# else:
#     print("enter the value greater than 2")   
# ____________________________________________________
