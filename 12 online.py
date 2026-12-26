"""#Q17. Count Special Characters in a String
# Take a string as input and count how many special characters
# are present in it.
# A special character is anything that is NOT a letter (a-z, A-Z),
# NOT a digit (0-9) and NOT a space.
# Example:
# Input: "Hi! Call me @ 9am #today"
# Output:
# Total special characters: 3 (!, @, #)"""

# text = input("Enter your string : ")
# special_count = 0
# for ch in text:
#     if 'A' <= ch <= 'Z' :
#         pass
#     elif 'a' <= ch <= 'z':
#         pass
#     elif ch == ' ':
#         pass
#     elif '0' <= ch <= '9':
#         pass
#     else:
#         special_count += 1
# print (f" Total no. of special count is {special_count}")

""" Q18. Sum of Squares of Even Numbers
Take an integer N as input and calculate the sum of the squares
of all even numbers from 1 to N.

Example:
Input: 6
Output: 56
(Explanation: 2*2 + 4*4 + 6*6 = 4 + 16 + 36 = 56)
"""

# n = int(input('Enter your number'))
# total_sum  = 0
# for i in range(1, n+1):
#     if i%2==0:
#         total_sum = total_sum + (i * i)
# print(total_sum)

""" Q19. Product of Odd Numbers from 1 to N
Take an integer N as input and calculate the product of all
odd numbers from 1 to N.

Example:
Input: 7
Output: 105
(Explanation: 1 * 3 * 5 * 7 = 105)

"""
n = int(input('Enter your number : '))
product  = 1
for i in range(1, n+1):
    if i%2 != 0:
        product = product * i
print(product)
