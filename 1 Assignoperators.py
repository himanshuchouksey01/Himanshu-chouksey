# Assignment operators
# Short hand operators

""" += , -= ,*= , /=, //= , %= , **= """

# a = 10
# a = a+10 # 20
# a = a+10 #30
# a = a+10 #40
# a = a+10 # a=50
# print (a) # a=50

""" instead of this use 
a = 10
a += 10
a += 10
a -= 10
a *= 10
print(a)"""

sum = 0
sum += 1
sum += 2
sum += 3
sum += 4
sum += 5
print (sum)

""" Comparison operators
comparison operators result will always be in boolean( true or false)
( == , != , < , > , <= , >= ) """

print (12 == 12.0) # True
print (12 == 12.1) # False
print (12 != 45) # True
print (5 <= 5)  # True
print (5 <= 6)  # True
print (45 != 45) # False

a = 10
b = 20
c = 30
d = 5
print (c>b,c>a,c>d) 

""" for multiple comparisons at a time we use 
Logincal Operators ( and , or , not )"""

# And operator -> all the comparison must be true , then only the result will be true
# if even a single comparison is false then whole result is false
print (c>b and c>a and c>d) # if all 3 ans are true so final result is true

a = 10
b = 20
c = 30
d = 40
print (c>b,c>a,c>d) 
print (c>b and c>a and c>d) # false since lst condn is false

""" or operator - out of all the comparisons if even a single comparison is true
then the whole result will be true """

print ( 12 != 12 or 34 >56 or 34 < 12 or 34 != 80 ) # (lasrt condn is true so true)
print ( 12 != 12 or 34 >56 or 34 < 12 or 34 != 34 ) # since all false

""" not operator -> this operator converts True to False and False to True """
print (12 == 12) # True
print (not 12 == 12) # False

print ((not 12 != 45 or 12 == 34 or not bool(0)) or (23 == 23 and 45 != 34 and 34 > 89)) # true
