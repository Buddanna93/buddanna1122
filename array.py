# import array as arr
# a=arr.array("d",[1.1,2.2,3.3,4.4,5.5])
# a.append(6.6)
# a.extend([2.2,3.4])
# a.insert(1,1.0)
# a.pop(2)
# print(a)

# import array as arr
# arr1=arr.array('d',[1.1,2.2,3.3,4.4,5.5,6.6])
# for value in arr1:
#     print(value,end=" ")


# import array as arr
# arr1=arr.array('i',[10,20,30,40])
# value=20
# if value in arr1:
#     print(arr1.index(value))
# else:
#     print("not found")

# import array as arr
# arr1=arr.array('i',[5,10,15,20])
# res=arr1.index(20)
# print(res)


# import array as arr
# arr1=arr.array('i',[1,2,3,4,5])
# total=0
# for i in arr1:
#     total+=i
# print(total)

# import array as arr
# arr1=arr.array('i',[1,2,3,4,5])  
# largest=arr1[0]
# for i in arr1:
#     if i>largest:
#       largest=i
# print(largest)


# import array as arr
# arr1=arr.array('i',[1,2,3,4,5])
# print(min(arr1))


# import array as arr
# arr1=arr.array('i',[1,2,3,4,1,5])
# count=0
# for i in arr1:
#      if i==1:
#           count +=1
# print(count)

# import array as arr
# arr1=arr.array('i',[1,2,3,4,1,5])
# print(arr1.count(1))


# # 7️⃣ Print array elements using index.
# import array as arr
# arr1=arr.array('i',[1,2,3,4,1,5])
# for i in range(len(arr1)):
#     print("index:",i,"values:",arr1[i])

# # 8️⃣ Reverse an array.
# import array as arr 
# arr1=arr.array('i',[1,2,3,4,1,5])
# for i in arr1[::-1]:
#     print(i,end=" ")

# # 9️⃣ Check whether an element exists in an array.
# import array as arr
# arr1=arr.array('i',[1,2,3,4,1,5])
# if 4 in arr1:
#     print("it will exist")
# else:
#     print("not exist")
 

# # 10️⃣ Find the length of an array. how to get the logic
# import array as arr
# arr1=arr.array('i',[10,20,30,40,50])
# count=0
# for i in arr1:
#     count+=1
# print(count)


# # 11️⃣ Add a new element to the array.
# import array as arr
# arr1=arr.array('i',[1,2,3,4,5])
# arr1.append(6)
# print(arr1)

# # 12️⃣ Insert an element at a specific position.
# import array as arr
# arr1=arr.array('i',[1,2,4,5,6])
# arr1.insert(2,3)
# print(arr1)


# # 13️⃣ Remove an element from the array.
# import array as arr
# arr1=arr.array('i',[1,2,3,4,5,6])
# arr1.remove(3)
# print(arr1)

# # 14️⃣ Find the average of array elements.
# import array as arr
# arr1=arr.array('i',[1,2,3,4,5])
# total=0
# count=0
# for i in arr1:
#     total +=i
#     count +=1
# average=total / count
# print(average)


# # 15️⃣ Copy elements from one array to another.
# import array as arr
# l1=arr.array('i',[10,20,30,40,50])
# l2=arr.array('i',l1)
# print(l1)
# print(l2)

# # 16️⃣ Merge two arrays.
# import array as arr
# arr1=arr.array('i',[1,4,3,7])
# arr2=arr.array('i',[2,5,6])
# arr3=arr1+arr2
# arr3=arr.array('i',sorted(arr3))
# print(arr3)


# import array as arr

# arr1 = arr.array('i', [1, 3, 4, 7,8])
# arr2 = arr.array('i', [2, 5, 6,])

# arr3 = arr.array('i')

# i = j = 0

# while i < len(arr1) and j < len(arr2):
#     if arr1[i] < arr2[j]:
#         arr3.append(arr1[i])
#         i += 1
#     else:
#         arr3.append(arr2[j])
#         j += 1

# while i < len(arr1):
#     arr3.append(arr1[i])
#     i += 1

# while j < len(arr2):
#     arr3.append(arr2[j])
#     j += 1

# print(arr3)


# import array as arr

# arr1 = arr.array('i', [1, 3, 4,7])
# arr2 = arr.array('i', [2, 5, 6])

# arr3 = arr.array('i')

# i = j = 0

# while i < len(arr1) and j < len(arr2):
#     if arr1[i] < arr2[j]:
#         arr3.append(arr1[i])
#         i += 1
#     else:
#         arr3.append(arr2[j])
#         j +=1

# # 1.Creating integer array
# import array as arr
# arr1=arr.array('i',[1,2,3,4,5])
# print(arr1)


# # 2.creating float array
# import array as arr
# arr1=arr.array('f',[1.1,2.2,3.3,4.4,5.5])
# print(arr1)

# #3.creating the empty array
# import array as arr
# arr1=arr.array('i')
# print(arr1)

# # 4.access by using index
# import array as arr
# a=arr.array('i',[10,20,30,40,50])
# for i in range(len(a)):
#     print(i,a[i])

# # 5.find the length
# import array as arr
# l1=arr.array('i',[1,2,3,4,5])
# len=0
# for i in l1:
#     len+=1
# print(len)

# # 6.Average of elements
# import array as arr
# a=arr.array('i',[1,2,3,4,5])
# avg=0
# count=0
# for i in a:
#     avg+=i
#     count+=1
# total=avg / count
# print(total)



# 7.Merge in sorted order

# import array as arr
# l1=arr.array('i',[1,5,3,7])
# l2=arr.array('i',[2,6,4,8])

# l1=arr.array('i',sorted(l1))
# l2=arr.array('i',sorted(l2))

# l3=arr.array('i')
# i=j=0
# while i<len(l1) and j<len(l2):
#     if l1[i] < l2[j]:
#         l3.append(l1[i])
#         i+=1
#     else:
#         l3.append(l2[j])
#         j+=1

# while i<len(l1):
#     l3.append(l1[i])
#     i+=1

# while j<len(l2):
#     l3.append(l2[j])
#     j+=1

# print(l3)



# # 8.Reverse array (logic & slicing)
# import array as arr
# l1=arr.array('i',[1,2,3,4,5,6])
# l2=arr.array('i')
# for i in range(len(l1)-1,-1,-1):
#     l2.append(l1[i])
# print(l2)

# # 9.Sort array
# import array as arr
# l1=arr.array('i',[2,5,1,3,4])
# l2=arr.array('i',sorted(l1))
# print(l2)

# # 10.manual sort logic
# import array as arr
# l1=arr.array('i',[5,1,2,3,4])
# n=len(l1)
# for i in range(n):
#     for j in range(i+1,n):
#         if l1[i] > l1[j]:
#             l1[i],l1[j]=l1[j],l1[i]
# print(l1)

# 11.frequency of elements
# l1=[1,1,2,3,3,3,2]
# for i in set(l1):
#     print(i,"->",l1.count(i))


# # #11.frequency of elements by using the dictionary
# l1=[1,1,1,2,2,3]
# freq={}
# for i in l1:
#     if i in freq:
#         freq[i]+=1
#     else:
#         freq[i]=1
# print(freq)


# # 12.array sorted duplicates
# import array as arr
# a=arr.array('i',[1,2,3,1,1,2,3,2])
# count=1
# for i in range(1,len(a)):
#     if a[i] !=a[i-1]:
#         a[count]=a[i]
#         count +=1
# print(count)
# print(a[:count])


# # # 13.array sorted duplicates(1,1,1,2,2,3) two duplicates are ok and remaining one 
# import array as arr
# a=arr.array('i',[1,1,1,2,2,3])
# count=2
# for i in range(2,len(a)):
#     if a[i] != a[count-2]:
#         a[count]=a[i]
#         count +=1
# print(count)
# print(a[:count])

# class student:
#     def set_name(self,name):
#         self.name = name
# s1=student("budda")
# s1.set_name("budda")
# print(s1.name)



# # # 9️⃣ Check whether an element exists in an array.
# import array as arr
# l1=arr.array('i',[1,2,3,4,5])
# if 5 in l1:
#     print("it will found")
# else:
#     print("not found")

# find the length of the array
# import array as arr
# l1=arr.array('i',[1,2,3,4,5])
# count=0
# for i in range(len(l1)):
#     count=count+1
# print(count)


# #15.first i want even numbers than other num
# import array as arr
# l1=arr.array('i',[1,2,3,4,5,6,7,8])
# even=[]
# odd=[]
# for i in l1:
#     if i%2==0:
#         even.append(i)
#     else:
#         odd.append(i)
# l2=even+odd
# print(l2)



