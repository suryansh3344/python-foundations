# functions

# a = 121







# copy =a 
# rev =0
# while a>0:
#     rev = rev*10 + a%10
#     a =a//10
# if copy ==rev:
#     print("palindrome number")
# else:
#     print("not a palindrome number")










# the problem is we cannot use this code for multiple variable , it can be only used for (a)

# solution to this problem is function and lets  see the syntax
 # 1 inbuild function
 #eg
# print()
# input()
# int()
# float()

# 2 user defined functions
# def hello():
#     print("hello how are you doing?")

# hello()
# def palindrome(a):
#     copy =a 
#     rev =0
#     while a>0:
#         rev = rev*10 + a%10
#         a =a//10
#     if copy ==rev:
#         print("palindrome number")
#     else:
#         print("not a palindrome number")

# a= 121
# b =566
# c =456
# d = 235
# palindrome(a)
# palindrome(b)
# palindrome(c)
# palindrome(d)
    

# parameters and arguments
# def addition(a,b,c):
#     print(f"your 3 numbers sum is {a+b+c}")
# addition (12,12,12)

# types of arguments
#1) positional arguments

# def info(name,age,number,email):
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f" your email is {email}")

# sitaution 1 -> you have to provide age before name 
# you havve default/keyword arguments 
# info("akrsh",24,email="asfdg",number=3893)

# you cannot use any positional argument after keyword argument

# situation --> you dont have the number of one student 
# here you can  use default parameters

# def info(name,age,,email,number=None):
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f" your email is {email}")

# info("harsh",23,"harsh@gmail.com",3232441)

# after default parameters you cannot write normal parameters 


# def hello1():
#     hello2()
#     print("hello1")

















#return keyword

# def hello():
#     print("how are you")
#     return "what is your name"



# print(hello())



# print numbers from 1-1000
# you cannot use for loop
# you cannot use while loop



# def numbers(n):
#     if n ==500:
#      return None
#     numbers(n+1)
#     print(n)

# numbers(1)
    
