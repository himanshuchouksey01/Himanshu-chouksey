""" to print table """

# n = int(input("ENter a number"))
# i = 1

# while i<=10:
#     print(f" {n} * {i} = {n*i}")
#     i+=1

""" #2 Take an integer N as input and calculate its factorial.
# The factorial of N is the product of all integers from 1 to N.
# Factorial of 0 is 1. If N is negative, print
# "Factorial is not defined for negative numbers".

# Example:
# Input: 5
#Output: 120
# (Explanation:*2*3*4*5 = 120)"""

# n = int(input("ENter a number"))
# if n<0:
#     print("factorial is not defined")
# else:
#     fact = 1
#     i = 1
#     while i <= n :
#         fact *= i
#         i+=1
#     print(fact)

""" Take an integer N as input and calculate the product of all
#odd numbers from 1 to N.

* Example:
# Input: 7
#Output: 105
* (Explanation: 1*3*5*7 = 105)"""

# n = int(input("ENter a number : "))
# product = 1
# i = 1
# while i <= n:
#     if i%2 != 0:
#         product *= i
#     i = i + 1
# print(product)

""" keep taking integers as input from the user and keep adding them and stop 
when input is 0 and print sum without inbcludiong zero """

# add = 0
# while True:
#     n = int (input("enter your number : "))
#     if n==0:
#         break
#     else:
#         add = add + n
# print(add)

"""#4 Take an integer N as input and print its ti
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
(Explanation: 7 * 8 = 56 is greater than 50, so the loop stops) """

# n = int(input("enter a number : "))
# i = 1
# while n<10: 
#     result = n*i
#     if result >50:
#         break
#     print(f"{n}*{i} = {result}")
#     i = i+1

""" #6 Take a string as input and count how many vowels (a, e, i, o, u)
# are present in it.
#Count both uppercase and lowercase vowels.
# Use a while loop and an index to access each character.

#Input: "This is Sheryians"
# Example:
# Output: 3
# (Explanation: e, o, o)"""

# s = input("enter a string : ")
# count = 0
# i = 0

# while i<len(s):
#     if s[i] in "aeiou":
#         count+=1
#     i += 1
# print(count)

""" """
#7 Take two integers N and D as input.
# Count how many times the #digit D appears in N.
# Example:
#Input: N 15251, D = 5
# Output: 2
# (Explanation: digit 5 appears 2 times)

# n = int (input("enter N: "))
# d = int (input("enter D: "))
# count = 0

# while n>0:
#     digit = n%10
#     if digit == d:
#         count += 1
#     n = n//10
# print(count)



