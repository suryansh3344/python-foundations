# # # n = int(input("tell me your number:"))
# # # count = 0
# # # for i in range(1,n+1):
# # #     if i%3==0 and i%5==0:
# # #         count = count +i
# # #         print(i)
# # # print(count)

# # n = int(input("tell me your number "))
# # count =0
# # for i in range(1,n+1):
# #     if i%3==0 and i%5==0:
# #         count = count + i
# #         print(i)
# # print(count)
# n = int(input("tell me your number :"))
# sum =0
# for i in range(1,n+1):
#     if i%2 != 0:
#         sum = sum+i
# print(f'sum is {sum}')





text = input("enter your text:")
count = 0
for i in text:
    if i in ('aeiouAEIOU'):
        count +=1
print(count)