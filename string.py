# #string
# s = "python"
# print(s[0])   # p
# print(s[3])   # h

# s = "hello"
# print(s.upper())   # HELLO
# print(s.lower())   # hello
# print(s.capitalize()) # Hello
# print(s.replace("h","H"))  # Hello
# print(s.strip())   # removes spaces

# #tuple
# t = (10, 20, 30, 40)
# print(t[0])    # 10
# print(t[1:3])  # (20, 30)


# #set
# s = {10, 30, 20}
# print(s)   # order may change


# #ex
# l = [1, 2, 2, 3, 3, 4]
# s = set(l)
# print(s)     # {1, 2, 3, 4}


# #dictionary
# d = {"a": 10, "a": 20}
# print(d)     # {"a": 20}


# #example 
# product = {"id": 101, "price": 500, "stock": 20}



# #dictionary containing 8 methods 
# #using the all methods 
# d = {"name": "Buddanna", "age": 22}
 
# print(d.keys())
# print(d.values())
# print(d.items())

# print(d.get("name"))

# d.update({"city": "Bangalore"})
# print(d)

# d.pop("age")
# print(d)

# d.clear()
# print(d)

# l1=[10,20,30,40,50]
# print(l1)
# l1.append([100,200])

# #1. print(1,10)numbers ?
# for i in range(1,10+1):
#     print(i)


#  #2.print even numbers ?
# for i in range(1,20+1):
#     if i%2==0:
#         print(i)


# #3.print odd numbers from 1 to 20?
# for i in range(1,20+1):
#     if i%2!=0:
#         print(i)


# #4.print multiplication table 5 ?
# for i in range(1,11):
#     print(5,"x",i,"=",5*i)


# # #5.print every num in a list [10,20,30,40]
# l1=[10,20,30,40]
# for i in l1:
#     print(i)


# # 6.print the sum of the numbers from 1 to 50
# n=int(input("n: "))
# sum=0
# for i in range(1,51):
#     sum=sum+i
# print(sum)


# # #7.count how many numbers are even ?
# l1=[1,2,5,8,10,13,16]
# count=0
# for i in l1:
#     if i%2==0:
#          count+=1
# print(count)

# # #8.print num from 20 to 1 
# for i in range(20,0,-1):
#     print(i)

# # #9.print square from 1 to 10
# n=int(input("n: "))
# for i in range(1,11):
#     print(i*i)


# #10.print only values greater than 50 from
# l1=[45,67,89,23,50,90,12]
# for i in l1:
#     if i>=50:
#         print(i)


# # #11.print the prime num between the 1 to 50
# n=int(input("n: "))
# for n in range(2,51):
#     for i in range(2,n):
#         if n%i==0:
#             break
#     else:
#         print(n)

# #12.find the largest number in a list with out using max()
# l1=[10,5,25,15,20,33,45,30]
# largest=l1[0]
# for i in l1:
#     if i>largest:
#         largest=i
# print(largest)


# #13.print the factorial of a num (use for loop)
# n=int(input("n: "))
# fact=1
# for i in range(n):
#     fact=fact*(i+1)
# print(fact)


# # using the while loop ?
# n=int(input("n: "))
# fact=1
# while n>0:
#     fact=fact*n
#     n-=1
# print(fact)

# # 14.count how many times the num 10 appears in l1=[10,20,30,40]
# l1=[10,20,10,30,10,40]
# print(l1)
# res=l1.count(10)
# print(res)

# # 15.print this pattern
# # *
# # **
# # ***
# # ****
# # *****

# for i in range(1,6):
#     print("*"*i)


# # #if :else conditions

# # #1.check positive num or negative number
# n=int(input("n: "))
# if n<0:
#     print("it is negative")
# else:
#     print("it is positive")


# # #2.check even or odd
# n=int(input("n: "))
# if n%2==0:
#     print("it is even")
# else:
#     print("it is odd")

# # 3.check you are eligible for vote are not
# age=int(input("n: "))
# if age>=18:
#     print("you are eligible to vote")
# else:
#     print("you are not aligible to vote")


# # 4.check a num divisivle by 5?
# n=int(input("n: "))
# if n%5==0:
#     print("it is divisible by 5")
# else:
#     print("it is not divisible by 5")

# # 5.allowing the exam ?
# attendence=int(input("n: "))
# if attendence>=75:
#     print("allow the exam")
# else:
#     print("not allow the exam")

# # #6.find the largest one
# n1=13
# n2=77
# if n1>n2:
#     print(n1)
# else:
#     print(n2)


# # #7.Input 3 numbers and print the biggest.
# n1=30
# n2=35
# n3=25
# if n1>n2 and n1>n3:
#     print(n1)
# elif n2>n1 and n2>n3:
#     print(n2)
# else:
#     print(n3)


# # #8️⃣ Leap year or not
# n=int(input("n: "))
# if n%4==0:
#     if n%100==0:
#         if n%400==0:
#             print("it is leap year")
#         else:
#             print("non leap year")
#     else:
#         print("it is a leaf year")
# else:
#     print("it is not a leaf year")

# # 9.Marks input:
# # ≥ 90 → A
# # ≥ 80 → B
# # ≥ 70 → C
# # Else → Fail

# n=int(input("enter the marks: "))
# if n>=90:
#     print("a")
# elif n>=80:
#     print("b")
# elif n>=70:
#     print("c")
# else:
#     print("fail")



# # 🔟 Temperature check
# # If temp > 30 → “Hot”
# # If temp 20–30 → “Warm”
# # Else → “Cold”

# temp=int(input("enter the temperature: "))
# if temp>30:
#     print("it is hot")
# elif 20<=temp<=30:
#     print("it is warm")
# else:
#     print("it is cold")



# # 1️⃣1️⃣ Check vowel or consonant
# # Input a character.
# # Check if it is a vowel (a,e,i,o,u).
# n=input("enter a character: " )
# n.lower()
# if n in ["a","e","i","o","u"]:
#     print("it is vowels")
# else:
#     print("it is consonant")



# # 1️⃣2️⃣ Username check

# # If input username == “admin”, print “Login successful”.
# # Otherwise print “Invalid user”.
# username=input("enter the username: ")
# if username == "admin":
#     print("valid")
# else:
#     print("not valid")


# # ✅ List / Number Check
# # 1️⃣3️⃣ Check if number exists in list

# # If 10 is present in the list → print found
# # Else → print not found.

# l1=[5,10,15,25,30,40]
# if 10 in l1:
#     print("it is found")
# else:
#     print("not found")

# # 1️⃣4️⃣ Maximum of list using if conditions
# # Find the largest number in a list without using max().
# l1=[10,21,12,15,66,35,25] 
# largest=l1[0]
# for i in l1:
#     if i>largest:
#         largest=i
# print(largest)

# # # 1️⃣5️⃣ Password strength
# # # If password length ≥ 8 → strong
# # # Else → weak
# l1=input("enter the password: ")
# if len(l1)>=8:
#     print("it is strong")
# else:
#     print("it is week")



# # 1️⃣6️⃣ Check if number is between 1 and 100

# # If 1 ≤ number ≤ 100 → valid 
# # Else → invalid

# num=int(input("enter the valid num: "))
# if  1<=num<=100:
#     print("it is valid")
# else:
#     print("it is in valid")   




# # 1️⃣7️⃣ Even and multiples

# # If a number is even and divisible by 3 → “Special number”
# # Else → “Normal number”
# n=int(input("n: "))
# if n%2==0 and n%3==0:
#     print("it is special num")
# else:
#     print("it is normal num")



# # using while loop:
# # 1️⃣ Print numbers from 1 to 10
# # Use a while loop.
# n=1
# while n<10:
#     print(n+1)
#     n+=1


# # 2️⃣ Print even numbers from 2 to 20
# # Start from 2 and increment by 2.
# n=2
# while n<=20:
#     print(n)
#     n+=2


# # 3️⃣ Print numbers in reverse
# # Example: from 10 to 1.
# n=10
# while n>=1:
#     print(n)
#     n-=1


# # 4️⃣ Print the multiplication table of a number
# # Input: 5
# # Output: 5 10 15 20 … 50
# n=5
# i=1
# while i<=10:
#     print(n,"x",i,"=",n*i)
#     i+=1


# # 5️⃣ Sum of first N numbers
# # Input N → use while loop → output sum.
# n=int(input("n: "))
# i=1
# sum=0
# while i<=n:
#     sum=sum+i
#     i+=1
# print(sum)


# # 6️⃣ Count digits in a number
# # Example: 3456 → output 4.
# n=int(input("n: "))
# count=0
# while n>0:
#     count+=1
#     n=n//10
# print(count)


# # 7️⃣ Print all characters in a string one by one
# # Using while (no for loop).
# n=input("enter the string: ")
# i=0
# while i<len(n):
#     print(n[i])
#     i+=1


# # 8️⃣ Find factorial of a number
# # Use while loop.
# n=int(input("n: "))
# i=1
# fact=1
# while i<n:
#     fact=fact*i
#     i+=1
# print(fact)


# # 9️⃣ Keep taking input until user enters 0
# # Stop when user enters 0.
# n = int(input("Enter a number (0 to stop): "))

# while n != 0:
#     print("You entered:", n)
#     n = int(input("Enter a number (0 to stop): "))#it is used tho the take next input

# print("Stopped! You entered 0.")



# # 🔟 Print “Hello” 5 times
# # Simple counter loop.
# n=int(input("enter the num: "))
# i=0
# while i<n:
#     print("hello")
#     i+=1

