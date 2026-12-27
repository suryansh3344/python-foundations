# for i in range (1,n+1):
# # # # # # # # # # # # # # # # #     if n%i == 0:
# # # # # # # # # # # # # # #         print(i)
# # # # # # # # # # # # # # # # n = int(input("tell me your number"))
# # # # # # # # # # # # # # # # for i in range (1,n):
# # # # # # # # # # # # # # # #     if n%i == 0:
# # # # # # # # # # # # # #         print(i)
# n = int(input("tell me your number "))
# sum = 0
# for i in range(1,n//2+1):
#     if n%i == 0:
#          sum = sum+i
#     if n == sum:
#      print("print perfect nummber") 
# else:
#      print("not a perfect number ")
# # # # # # # # # # # # # # # break, continue, else
# # # # # # # # # # # # # # for i in range(1,6):
# # # # # # # # # # # # # #     print("how are you")
# # # # # # # # # # # # # #     print(" what is your name")
# # # # # # # # # # # # # #     print(" what is your age ")
# # # # # # # # # # # # # #     if i==3:
# # # # # # # # # # # # # #         break
# # # # # # # # # # # # # n = int(input(" tell me your number"))
# # # # # # # # # # # # # count=0
# # # # # # # # # # # # # for i in range(1,n+1):
# # # # # # # # # # # # #     if n%i == 0:
# # # # # # # # # # # # #         count = count +1
# # # # # # # # # # # # #     if count == 2:
# # # # # # # # # # # # #         print('prime number')
# # # # # # # # # # # # # else:
# # # # # # # # # # # # #     print("not a prime number")
# # # # # # # # # # # n = int(input("tell me your number :"))
# # # # # # # # # # # count = 0
# # # # # # # # # # # for i in range (1,n+1):
# # # # # # # # # # #      if n%i ==0:
# # # # # # # # # # #         count = count+1
# # # # # # # # # # # if count == 2:
# # # # # # # # # # #    print("prime number")
# # # # # # # # # # # else:
# # # # # # # # # # #      print("not a prime number")

# # # # # # # # # # # approach 2
# # # # # # # # # # n = int(input("please tell me your number :"))
# # # # # # # # # # for i in range (2,n//2+1):
# # # # # # # # # #     if n%i == 0:
# # # # # # # # # #         print("your number is composite")
# # # # # # # # # #         break
# # # # # # # # # # else:
# # # # # # # # # #     print("your number is prime")

# # # # # # # # # # HCF of 2 numbers
# # # # # # # # # a = int(input("tell me your first number :"))
# # # # # # # # # b = int(input("tell me your second number "))
# # # # # # # # # if a>b:
# # # # # # # # #     for i in range(b,0,-1):
# # # # # # # # #         if a%i == 0 and b%i == 0:
# # # # # # # # #             print(f"HCF is {i}")
# # # # # # # # #             break
# # # # # # # # # else:
# # # # # # # # #     for i in range(a,0,-1):
# # # # # # # # #         if a%i ==0 and b%i ==0:
# # # # # # # # #             print(f"hcf is {i}")
# # # # # # # # #             break
# # # # # # # # # a = int(input("enter your first number :"))
# # # # # # # # # b = int(input("enter your second number :"))
# # # # # # # # # if a>b:
# # # # # # # # #     for i in range (b,0,-1):
# # # # # # # # #         if a%i ==0 and b%i==0:
# # # # # # # # #             print(f" hcf is {i}")
# # # # # # # # # else:
# # # # # # # # #         for i in range (a,0,-1):
# # # # # # # # #                      if b%i ==0 and a%i==0:
# # # # # # # # #                             print(f"hcf is {i}")
# # # # # # # # a = int(input("enter your first number :"))
# # # # # # # # b = int(input("enter your second number :"))
# # # # # # # # if a>b:
# # # # # # # #     for i in range (b,0,-1):
# # # # # # # #         if a%i==0 and b%i ==0:
# # # # # # # #             print(f"HCF is {i}")
# # # # # # # # else:
# # # # # # # #     for i in range (a,0,-1):
# # # # # # # #         if b%i ==0 and a%i==0:
# # # # # # # #             print(f"HCF is {i}")
# # # # # # # a= int(input('enter your first number :'))
# # # # # # # b = int(input("enter your second number:"))
# # # # # # # hcf = 1
# # # # # # # for i in range(1,a+1):
# # # # # # #     if a%i == 0 and b%i ==0:
# # # # # # #         hcf = i
# # # # # # # print(hcf)
# # # # # # a = int(input("tell your number:"))
# # # # # # b = int(input("tell your number "))
# # # # # # if a>b:
# # # # # #     for i in range (1,a+1):
# # # # # #         if 
# # # # # n = int(input("tell mw your number :"))
# # # # # for i in range (1,n+1):
# # # # #     if i*i == n:
# # # # #         print(f" {n} is a perfect square")
# # # # #         break
# # # # # else:
# # # # #     print(f"{n} is not a perfect SQUARE")
# # # # n = int(input("tell me your number ;"))
# # # # sum =0
# # # # for i in str(n):
# # # #     sum = sum + int(i)
# # # # print(sum)
# # # num = int(input('tell your nunber'))
# # # power = len(str(num))
# # # sum = 0
# # # for i in str(num):
# # #     sum += int(i)**power
# # #     if num ==sum:
# # #         print(f"{num} is Armstrong number")

# # n = int(input('tell me your number '))
# # sum =0
# # for i in range(1,n+1):
# #     if i%7==0:
# #         sum = sum+i
# # print(sum)
# text = input("enter your text")
# count = 0
# for ch in text:
#     if ch not in ("AEIOUaeiou"):
#         count +=1
# print(count)

#sum of all the digit


# n = int(input("tell me your number :"))
# sum = 0
# while n>0:
    
#     sum = sum +n%10
#     n = n//10
# print(sum)

# n = int(input("tell me your number :"))
# copy = n
# rev = 0
# while n>0:
#     rev = rev*10+n%10
#     n = n//10
# if copy == rev:
#     print("palindrome number ")
# else:
#     print("not a palindrome")
# n = int(input("tell me your number :"))
# while n>0:
#     print(n%10)
#     n = n//10
# n = int(input("tell me your number :"))
# copy = n
# rev = 0
# while n>0:
#     rev = rev*10 + n%10
#     n = n//10
# if copy == rev:
#     print('palindrome number ')
# else:
#     print('not a palindrome number ')
# n =int(input("tell me your number :"))
# copy = n
# rev = 0
# while n>0:
#     rev = rev*10 + n%10
#     n = n//10
# if copy == rev:
#     print("pelindrome number ")
# else:
#     print("not a palindrome number ")



# n =int(input("tell me your number:"))
# sum=0
# for i in range(1,n//2+1):
#     if n%i==0:
#         sum=sum+i
#     if n==sum:
#         print("perfect number ")
#     else:
#         print("not a perfect number ")





    



