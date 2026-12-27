# #
# year = int(input("enter the year "))

# if year % 4 == 0:
#     print("leap year ")

# elif year % 100 == 0:
#     print("not a leap year ")
# elif year % 400 == 0:
#     print("leap year ")

# #2
# if (year % 4 == 0 and year % 100 != 0 ) or ( year % 400 == 0):
#     print ("leap year ")
# else:
#     # print("not a leap year  ")



# # hour = int(input(" tell me your hour "))


# if hour< 0 or hour > 23:
#     print("invalid hour")
# elif hour >= 5 and hour<=11:
#     print(" good morning")
# elif hour >= 12 and hour <= 16:
#     print(" good afternoon ")
# elif hour >=12 and hour <=20:
#     print("good evening")
# else:
#     print("good night")


a = int(input (" tell your first no"))
b = int(input(" tell your second no"))
c = int(input(" tell your third no"))

if a == b and b == c :
    print("all are equal")
elif a>= b and a>= c:
    print(" a is greater ")
elif b >= a and b >= c:
    print(" b is greater")
else:
    print(" c is greater ")


