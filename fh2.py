## 1.reading (r)
# fh=open("file1.txt",'r')
# print(fh.read())
# fh.close()

##2
# fh=open("file1.txt",'r')
# print(fh.readline())
# fh.close()

##3
# fh=open("file1.txt",'r')
# print(fh.readlines())
# fh.close()

# ##4
# fh=open('file1.txt','r')
# print(fh.read(5))
# fh.close()
# if fh.closed:
#     print("file is closed ")
# else:
#     print("file is opened ")


# ##5
# fh=open('file1.txt','r')
# if fh.readable():
#     print("it is readable file")
# else:
#     print("it is not readable")



# #write mode('w')

# ##6(writing mode(w))
# fh=open('file1.txt','w')
# print(fh.write("buddannayadav"))#here overwrite happens in write mode


# #7(here atomatically creating the txt.file )
# fh=open("file2.txt",'w')
# print(fh.write("banglore"))##overwriting happens 

# ##8(chekingthat is write mode are not)
# l=open('file1.txt','w')
# print(l.writable())##true beacause it is write mode

##9(writing the multiple lines in the files)
# fh=open('file1.txt','w')
# l=['doraman\n','batman\n','spiderman\n','hitman\n']
# fh.writelines(l)
# fh.close()


# #append mode('a')

# fh=open('file1.txt','a')
# print(fh.tell())#10
# print(fh.write('cricket'))#7
# print(fh.tell())#17
# fh.seek(5)
# print(fh.tell())#5


# # #create mode('x')
# fh=open('file4.txt','x')# file is creating 
# # print('file is created')
# print(fh.tell())#0
# print(fh.write('i am don'))#8

# fh=open("file1.txt",'w')
# l1=['doraman\n','spiderman\n','hitman\n']
# fh.writelines(1)
# fh.close()

# fh=open('file1.txt','w')
# l=['doraman\n','batman\n','spiderman\n','hitman\n']
# fh.writelines(1)
# fh.close()

# fh=open("file6.txt",'x')
# print(fh.write("i am budda"))
