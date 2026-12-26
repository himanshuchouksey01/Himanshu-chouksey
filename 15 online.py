""" #4 Take an integer N as input and print its ti
from 1 to 10 using a while loop.
Stop the loop as soon as the result becomes greater than 50
#(use break).
#Example:
Input: 7
#Output:
# 7 * 1 = 7
# 7 * 2 = 14
# 7 * 3 = 21
# 7 * 4 = 28
# 7 * 5 = 35
# aligned 7 * 6 = 42
# 7 * 7 = 49
(Explanation: 7 * 8 = 56 is greater than 50, so the loop stops)"""

# n = int(input("enter a number : "))
# i = 1
# while n<10: 
#     result = n*i
#     if result >50:
#         break
#     print(f"{n}*{i} = {result}")
#     i = i+1

""" take an integer N as an input and print the sum of its first and lasrt digit """

# n = int(input("Enter any number : "))
# f = n
# l = n%10
# while f >= 10:
#     f = f//10

# print(f+l)

""" #9 Take an integer N as input, reverse it, and print the sum of the 
#original number and the reversed number.
# Example:
# Input: 123
# Output: 444
# (Explanation: reverse 321, so 123 + 321 444)"""

# n = int(input("enter a number : "))
# copy = n
# rev = 0

# while n>0:
#     digit = n % 10 
#     rev = rev*10 + digit
#     n = n//10
# print(copy+rev)
    

""" #10 Take an integer N as input and check whether 
it is an Armstrong #number. A number is Armstrong if the sum of cubes of its digits
# is equal to the number itself (for 3-digit numbers).
# Example:
# Input: 153
# Output: Armstrong number
# (Explanation: 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153)
# Input: 123
# Output: Not an Armstrong number """

# n = int(input("Enter your number : "))
# copy = n
# z = len(str(n))
# sum = 0
# while n>0:
#     temp = n%10 
#     sum = sum + temp ** z
#     n = n // 10
# if copy == sum:
#     print("yes its arstrong number")
# else:
#     print("not an armstrong number")
    


