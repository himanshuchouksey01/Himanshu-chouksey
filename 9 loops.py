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
    