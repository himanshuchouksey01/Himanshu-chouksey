""" Control flow statements -  'Loops' 
Types - 
1) For loop
2) While loop """

# For Loop

# a = range(10,20)  # (start,stop,steps)
# print(a)

a = range( 10,20) # 19 tak hi jayega as 20 pe stop ho raha h
for var in a:
    print(var)

"""" instead of above line use"""
for i in range( 10,20):
    print("Himanshu")

# start 20 to end 70
# -20 -> 20
# 80 -> -50 
# -20 -> -60

for i in range(20,71,1): # 1 indicates step if use 2 then 1 chhodkar print hoga 
    print(i)

for i in range (-20,21):
    print(i)

for i in range (80,-51,-1): # interval btw 80 to -50 reach when steps are -ve and to print till -50 use -51
    print(i)

for i in range( -20,-61,-1):
    print(i)

""" print the table of 5 """
for i in range(5,51,5):
    print(i)

""" print the table of 35 """
for i in range(35,351,35):
    print(i)

a = int(input(" Enter the number whose table is to be print : "))
for i in range (a, a*10+1 , a):
    print(i)

""" strong no. = 145 
bcz  1!  +  4!  +  5! 
1 + 24 + 120  = 145 """

""" accept an integer and print hello world n times 
n = int(input("Enter the number"))
for i in range(n): # if we use ( 1,n+1 ) in range it is also acceptable
    print("Hello world")"""

""" print natural numbers upto n 
for i in range (1,n+1):
    print(i)"""

""" reverse for loop print n to 1
n = int(input("Enter the number : "))
for i in range(n,0,-1):
    print(i)"""

""" take a number as input and print its table 
5 * 1 = 5
5 * 2 = 10

n = int (input("Enter the number whose table is to be print : "))
for i in range (1,11):
     print(f"{n} x {i} = {n*i}")"""

""" another"""
# n = int (input("Enter the number whose table is to be print : "))
# for i in range (n,n*10+1,n):
#     print(f"{n} x {i/n} = {i}")

""" summ upto n terms 
n = int(input("Enter the value till sum required"))
sum = 0
for i in range(1,n+1):
    sum = sum + i
#print("The sum is : ",sum)
print(f"The sum till {n} is {sum}") # agr for loop ke andar likh diya to n times print ho jayega""" 

"""# n = int(input("Enter the value whose factorial is required"))
# factorial = 1
# for i in range (1,n+1):
#      factorial = factorial * i
# print(f"your factorial is {factorial}") """

""" print the sum of all even and odd numbers in a range seperately """
# n = int(input("Enter any number : "))

# even_sum = 0
# odd_sum = 0 

# for i in range(1,n+1):
#     if i%2 == 0:
#        even_sum = even_sum + i
#     else:
#         odd_sum = odd_sum + i
# # print("sum of even no. is ",even_sum , "and your odd sum is ",odd_sum)    OR
# print(f"sum of even no. is {even_sum} and your odd sum is {odd_sum}")

""" print all the numbers which are either divisible by 3 or 5 
n = int(input("Enter any number : "))
for i in range(1,n+1):
    if i % 3 ==0 or i % 5==0 :
       print(i)"""

""" print all the factor of number """
# n = int(input("Enter any number : "))
# for i in range (1,n+1):
#     if n%i ==0:
#         print(i)

""" check for prime"""
# n = int(input("Enter any number : "))
# count = 0
# for i in range (1,n+1):
#     if n%i ==0:
#        count = count + 1
# if count == 2:
#        print("your no. is prime")
# else:
#      print("not prime") 

n = int(input("Enter any number : "))
for i in range (1,n+1):
    if n%i ==n and n%i == 0:
        print(i)

""" print the sum of all the factors of a number e.g. 50 - 1+2+5+10+25 but not 50 = 43"""
# n = int(input("Enter a number : "))
# sum = 0
# # for i in range(1,n): # except 50 so use n instead of n+1 'but for reducing time complexity'
# # isme loop n-1 time tak chaleg a but n//2 + 1 me loop half time par hi ruk jayega 
# for i in range(1,n//2 + 1): 
#     if n%i == 0:
#         sum = sum + i
# print(sum)

""" accept a no. and check if its perfect number or not 
(a no. whose sum of its factor is itsels except the same no.
e.g. 6 -> 1 + 2 + 3 = 6 )"""

# n = int(input("Enter a number : "))
# sum = 0
# for i in range(1,n//2 + 1): 
#     if n%i == 0:
#         sum = sum + i
# if sum == n:
#     print ("perfect no.")
# else:
#     print("not a perfect no.")


""" 'break' , 'continue' , 'else' """

# break

# for i in range (1,6):
#     if i==3:
#         break # i = 3 ke aage ke sare execute hona band ho jayega 
#     print("Enter your name")
#     print("Enter your age")
#     print("Enter your dob")

# # Continue

# for i in range (1,6):
#     if i==3:
#         continue # i=3 execute nahi hoga lekin uske aage ke sare execute hoge except i = 3
#     print("Enter your name")
#     print("Enter your age")
#     print("Enter your dob")

# Else always run on basis of break not used in continue fn

# for i in range (1,6):
#     print("how are you")
#     if i==3:
#         break
# else:
#     print("break was not encountered")

# for i in range(1,101):
#     if i%2 != 0:
#         continue
#     print(i)

"""  """
n = int(input("Enter a number : "))

for i in range(1,n+1):
    if n%i == 0:
      print(i)   # for printing factors

n = int(input("Enter a number : "))
count = 0
for i in range(1,n+1):
    if n%i == 0:
      count = count + 1
if count == 2:
   print ("Prime number")
else:
   print ("not prime but a composite no.")


""" Approach 2 """

# n = int(input("enter your number : "))
# for i in range (2, n//2 +1):
#     if n%i == 0:
#         print("composite number")
#         break # break lagana zaruri h
# else:
#     print("prime number")

""" HCF of 2 numbers """
# a = int(input("enter 1st number : "))
# b = int(input("enter 2nd number : "))

# if a > b : # chhote no. ko hi check karege humesha kyoki vhi HCF deta h humesha 
#     for i in range(b,0,-1):
#         if a%i == 0 and b%i == 0:
#             print("HCF is ",i)
#             break # highest milne ke baad aage searching ki zarurat hi nahi h isliye break
# else:
#     for i in range(a,0,-1):
#             if a%i == 0 and b%i == 0:
#                 print(f"HCF is {i}")
#                 break 

""" LCM of 2 numbers """

a = int(input("enter 1st number : "))
b = int(input("enter 2nd number : "))

if a > b : # greater no. ko hi check karege humesha kyoki vhi LCM deta h humesha 
    for i in range(1,a+1):
        if a*i % b == 0 :
            print("LCM is ",a*i)
            break # highest milne ke baad aage searching ki zarurat hi nahi h isliye break
else:
    for i in range(1,b+1):
        if b*i % a == 0:
            print(f"LCM is {b*i}")
            break 
