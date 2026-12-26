"""sum of multiples of 7
#Q8. Sum of Digits... of Multiples of 7
#Take an integer N as input and calculate the sum of all numbers from 1 to N that are divisible by 7.
# Example:
# Input: 30
# Output: 70
# (Explanation: 7+ 14 + 21 + 28 = 70)"""

# n = int(input("Enter a number : "))
# sum = 0
# for i in range(1,n+1):
#     if i%7==0:
#         sum = sum + i
# print(sum)

""" #Q.5)Q11. Count Consonants in a String

# Take a string as input and count how many consonants are present.
# Count only alphabets (a-z, A-Z) that are NOT vowels.
# Ignore spaces, digits and special characters.
# Example:
# Input: "Python 3!"
# Output:
# Total consonants: 5  (P, y, t, h, n)"""

# text = input("Enter anything : ")
# count = 0
# for i in text:
#     if i not in "aeiouAEIOU":
#         count+=1
# print(count)

""" to count only int numbers in any text """
# text = input("Enter anything : ")
# count = 0
# for i in text:
#     if "0"<=i and i<="9":
#         count+=1
# print(count)

"""#Q14. Sum of Even Numbers Not Divisible by 4
#Take an integer N as input and calculate the sum of all even # numbers from 1 to N that are NOT divisible by 4.
# Example:
# Input: 12
# Output: 18
# (Explanation: 2 + 6 + 10 = 18)"""
n = int (input("Enter a number"))
sum = 0
for i in range(1,n+1):
    if i%2 == 0 and i%4 != 0:
        sum += i
print(sum)

