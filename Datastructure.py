# #list

# #syntax

# # l = [12,13,14,15,26,48]


# # print(l)

# #superpower of list 


# # Hetrogenous nature


# # a list can store any type of data type at the same time
# #eg
# # a = [12,34,35,"hello",{1,2,3},True]


# # print(a)


# # # ordered

# # a = [10,20,30,40,50]
# # print(a[0])
# # print(a[0:3])


# # mutable
# # a=[10,20,3,40,50]
# # a[2] = 30
# # print(a)



# #duplicates😁
# #list can store duplicate items

# # a=[12,12,12,12,12,12,12]


# #list traversing

# a = [10,20,30,40,50]

# #method1 --> traversing over elements

# for i in a:
#     print(i)

# # method 2 --> literating over index


# for i in range(len(a)):
#     print(f"{i} -> {a[i]}")

# a = [10,20,30,40]
# a.append("kuch nhi")
# print(a)

# a= [10,20,30,40]
# a.pop(2)
# print(a)

# a=[10,20,30,40]
# a.remove(30)
# print(a)

# a=[10,20,30,40]
# a.reverse()
# print(a)

# a=[10,20,30,40]
# a.sort(reverse=True)
# print(a)
# a=[10,20,30,40,56,78,58]
# b=[]
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# print(b)
# a=[20,10,30,40,30,10,20]
# b=[]
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a==b:
#     print("palindromic list")
# else:
#     print("not a palindrome")
# a=[20,10,30,40,30,10,20]
# v =len(a)-1
# for i in range(0,len(a)//2):
#     if a[i] == a[v]:
#         v =v-1
#     else:
#         print("not a palindrome")
#         break
# else:
#     print("palindrome")
# a=[20,10,30,30,10,20]
# b=[]
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# if a==b:
#     print(" palindrome")
# else:
#     print("not a palindrome")
# v=len(a)-1
# for i in range(len(a)-1,-1,-1):
#     if a[i] == a[v]:
#         v = v-1
#     else:
#         print("not a palindrome")
#         break
# else:
#     print("palindrome")





