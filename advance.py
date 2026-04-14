# #file handling:

# #establishing a stream in read mode
# f1=open('file1.txt','r')
# #reading the data as single string
# s=f1.read()
# print(s)
# #closing the file
# f1.close()



# f1=open('file1.txt','r')
# #reading first 4 characters
# print(f1.read(4))
# print(f1.read())
# f1.close()


# f1=open('file1.txt','r')
# #reading a line
# print(f1.readline(),end=' ')
# print(f1.readline())
# f1.close()

# f1=open('file1.txt','r')
# print(f1.readline(5))
# print(f1.readline())
# f1.close()

# f1=open('file1.txt',)
# l1=f1.readlines()
# print(l1)
# f1.close()


# f1=open('file1.txt','r')
# print(f1.tell())
# print(f1.read(4))
# print(f1.tell())
# f1.seek(0)
# print(f1.tell())
# print(f1.read(4))
# f1.close()
 

# for i in range(1,101):
#     if i % 2 != 0:
#         print(i)




# a=255
# sumofeven=0 
# sumofodd=0
# while a<=855:
#     if a%2==0:
#         sumofeven=sumofeven+a
#     else:
#         sumofodd=sumofodd+a
#     a=a+1
# print(sumofeven)
# print(sumofodd)
# print(sumofodd+sumofeven)

# a=int(input()) 
# for i in range(0,a+1):
#     print(i)


# for i in range(1,20,2):
#     print(i+1)

# a = int(input())     # user enters a number, it is stored in variable 'a'

# for i in range(0, a+1):   # loop starts from 0 and goes up to 'a' (inclusive)
#     print(i)     


# a=22
# b=-22
# c=22.1
# print(type(a),type(b),type(c))


# a=True
# b=False
# c=22
# print(type(a),type(b),type(c))

# age=18
# if age>18:
#     print("you can  vote now")
# elif age==18:
#     print("you can vote")
# else:
#     print(None)


# if True:
#     print("i am budda")
# elif False:
#     print("i am elif")
# else:
#     print("i am yadav")

# # multiple conditions
# age=18
# if age>18 or age==18:
#     print("you can vote")
# else:
#     print("None")


# a=[1,2,3,4,5,6,7,8]
# for i in a:
#     print(i)


# #estimating a stream in mode
# f1=open('file1.txt','r')
# #verify file is readable or not
# if f1.readable():
#     print("readable file")
# else:
#     print("not areadable file")
# #verify file is writeable or not
# if f1.writable():
#     print("writeable file")
# else:
#     print("not writeable")
# #closed file or not
# if f1.closed:
#      print("file is closed")
# else:
#      print("file is open")
# #choosing the file
# f1.close()
# if f1.closed:
#     print("file is closed")
# else:
#     print("file is open")


# #establishing a stream in read mode
# f1=open('file1.txt','r')
# #verifying file is readable or not
# if f1.readable():
#     print("readable file")
# else:
#     print("not areadable file")
# #verifying file is writeable or not
# if f1.writable():
#     print("writable file")
# else:
#     print("not awritable file") 
# #verifying file is file closed or not 
# if f1.closed:
#     print("file is closed")
# else:
#     print("file is opened")
# #file close
# f1.close()
# if f1.closed:
#     print("file is closed")
# else:
#     print("file is open")


# #establishing a stream in readmode
# f1=open('file1.txt','w')
# #cursor position 
# print(f1.tell())#0
# #reading the file
# # print(f1.read())oi.unsupported operation.not readable
# # writing the file
# f1.write("ironman\n")
# # print(f1.tell())
# #closing the file
# f1.close()

# #establish a stream in the read mode
# f1=open('fille1.txt','w')
# #writing multiples lines into files
# l1=['ironman\n','doraman\n','budda\n']
# f1.writelines(l1)
# f1.close()


# #establishing a stream in appen mode
# f1=open('file1.txt','a')
# #cursor position
# print(f1.tell())
# #writing into file
# f1.write('doraman\n')
# print(f1.tell())
# f1.close()


# #append
# f1=open('file1.xt','a')
# print(f1.tell())
# f1.write('shakthiman/n')

# f1.close()

# f1=open('file1.txt','x')
# print(f1.tell())
# f1.write('shakthi man\n')
# f1.close()

# #exception handling
# print("start")
# try:
#     a=int(input("a: "))
#     b=int(input("b: "))
#     c=a/b
# except:
#     print("some errors occured")
# else:
#     print(c)
# finally:
#     print("i am finally")
# print("end")


# print("start")
# file_name=input("txt format:")
# try:
#   f=open('file_name','r')
# except:
#     print("some error occured")
# else:
#    print(f.read())
# finally:
#    print("i am finally")
# print("end")

# #normal function
# def add(a,b):
#     return(a+b)
# print(add)
# print(type(add))
# print(10,20)


# square=lambda x:x**2
# print(square(5))

# add=lambda a,b:a+b
# print(add(33,50))


# add =lambda a,b:a+b
# print(add)
# print(type(add))
# print(add(20,10))


# #cube
# cube=lambda n:n**3
# print(cube(8))



# #filter condition
# def filter_five(n):
#     if n%5==0:
#         return True
#     return False  
# l1=[10,3,5,7,88,45,32]
# res=[]
# for i in l1:
#     if filter_five(i):
#          res.append(i)
# print(res)


#  # using lambda
# l1=[10,3,5,7,88,45,32]
# res=list(filter(lambda n:n%5==0,l1))
# print(res)


# #movies names
# movies=['rrr','og','sahoo','bahubali','devara','pushpa']
# b=input ("b:")[0].lower()
# res=list(filter(lambda  n:n.lower().startswith(b),movies))
# print(res)


# #map
# l1=[1,2,3,4]
# res=list(map(lambda n:n**2,l1))
# print(res)

# #string
# l1=[1,2,3,4]
# res=list(map(str,l1))
# print(res)


# l1=[1,2,3,4]
# l2=[10,20,30,40]
# res=list(map(lambda x,y:x+y,l1,l2))
# print(res)


# #true or false
# l1=[100,200,4,0,55,43,67,0,33]
# res=list(map(bool,l1))
# print(res)


# #removing the 0 value 
# l1=[100,200,0,4,57,67,99,0,3,54]
# res=list(filter(bool,l1))
# print(res)


# f1=open('file1.txt','r')
# print(f1.readline(),end='')
# print(f1.readline(),end='')
# print(f1.readline())
# f1.close()


def is_prime(n):
    if n>1:
        for i in range(2,n):
            if n%1==0:
                return False
        else:
            return True
    else:
        return False

start = 50
end=250
for i in range(start,end):
    if is_prime(i):
        print(i,end=" ")
