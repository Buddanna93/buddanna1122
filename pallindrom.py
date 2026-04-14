# # pallindrom using while conditions
# n=121
# temp=n
# res=0
# while n>0:
#     rem=n%10
#     res=res*10+rem
#     n=n//10
# if temp==res:
#     print("it is pallindrom")
# else:
#     print("it is not  pallindrom")


# # printting the numbers 1 to 50,100,200............
# def pallindrome(n):
#     res=0
#     while n >0:
#         rem=n%10
#         res=res*10+rem
#         n=n//10
#     return (res)
# n=int(input("n: "))
# for i in range(1,n+1):
#     if pallindrome (i)==i:
#         print(i,end=" ")



#  #implicit
# n=input()
# if n==n[::-1]:
#     print("it is pallindrom")
# else:
#     print("not a pallindrom")

# # explicit
# n=int(input("n: "))
# s=str(n)
# if s==s[::-1]:
#     print("if it pallindrom")
# else:
#     print("not a pallidrom")


