# n =int(input("number "))
# largest =0
# while n>0:
#     digit = n%10
#     if digit>largest:
#         largest = digit
#     n = n//10
# print(largest)

text = input(" your input:")
result = "" 
for char in text:
    if char == " ":
        result = result + "-"
    else:
        result = result+char
print(result)



