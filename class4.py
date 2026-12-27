#operator

#arthmetic operator 
#(+,-,*,/    )
a = 12
b = 30
print(a+b)
print(a-b)
print(a*b)
print(a/b)
# basic division will always answer you in float 
print(int(30/6))
print(20//5)
# this will automatically change your data type in integer

# % this operator wil give you remainder 

print(26%5)


# ** this operator is used for power calculation 
print(12**2)

# take input of three numbers - principle , rate , time 
# calculate there simple interest

#
#p = int(input("tell your principle amount :-"))
#r = float(input("tell your rate of interest :-"))
#t = int(input("tell your time in years :-"))

#si = (p*r*t)/100
#ci = (p*(1 + (r/100)**t)) - p

#print(f" your simple interest is {si}")
#print(f" your compound interest is {ci}") 

# assigment  operator
#shorthand operator
#(+= , -=, *= ,/= //=, %=, **=)


sum = 1
sum += 1
print(sum)

# comparision operator
#(== , != , <,> , <= , >=)
# comparision operator result will always in boo
print( 12==12)
print(5<=5)
# logical operator 
#(and , or , not)

a = 10 
b = 20
c = 30 
d = 5
# and opeator 
# ~ all the comparision must be true , then only the result will true 
# if even a single comparision is false whole result will be false

print(c > b and c > a and c > d)

# or operator 
# out of all the comparision if even a single comparision is true then the whole result is true 

print(12 != 12 or 34 > 56 or 78 != 78 or 34 > 78)

# not operator
# this operator converts true to false and false to true

print( not 12 ==12)

print((not 12 != 45 or 12 == 34 or not bool(0))) or (23 == 23 and 45 != 34 and 34 > 89)






