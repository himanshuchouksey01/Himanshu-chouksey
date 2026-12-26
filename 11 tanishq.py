""" HCF """
# a = int(input("Enter 1st number"))
# b = int(input("Enter 2nd number"))

# hcf = 1 # assume
# for i in range(1,a+1):
#     if a%i == 0 and b%i == 0:
#         hcf = i
# print(hcf)

""" LCM """

# a = int(input("Enter 1st number"))
# b = int(input("Enter 2nd number"))

# if a>b:
#     for i in range(1,a+1):
#         if a*i % b == 0:
#             print(a*i)
#             break
# else:
#     for i in range (1,b+1):
#         if b*i % a == 0:
#             print(b*i)
#             break

""" check whether a number is perfect square """
# a = int (input("Enter a number : "))
# for i in  range (1 , a+1):
#     if i*i == a:
#         print(f"{a} is a sqaure of {i}")
#         break
# else:
#     print(f"{a} is not a perfect square")

""" q eg 1028 -> 1+0+2+8 = 11 """

# n = int(input("enter a number : "))
# sum = 0

# for i in str(n): # to make the number as string
#     sum = sum + int(i) # as string cant add together so convert into int
# print(sum)

""" Armstrong number e.g. 153 -> 1^3 + 5^3 + 3^3 = 1+125+27 = 153"""

# n = int(input("enter a number : "))
# power = len(str(n)) # len of int is not posiible to define
# sum = 0

# for i in str(n): # to make the number as string
#     sum = sum + int(i)**power # as string cant add together so convert into int
# print(sum) # to show sum of all numbers
# if sum == n:
#     print (f"{n} is an armstrong number")
# else:
#     print("not an armstrong number")

""" pallindrome no. jinko piche se bhi padho to same hi hote h - naman"""
n = input("Enter anything to check pallindrome ")
rev = str (n[::-1])
if rev == n:
    print("pallindrome no.")
else :
    print("not a pallindrome number")

