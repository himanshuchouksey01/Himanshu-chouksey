# text = "Anurag"
# count = 0
# for i in text :
#     if i in "aeiouAEIOU":
#         count = count + 1
# print(count)

"""Q7. Count Occurrences of a Character in a String
#Take a string and a target
#character as input from the user.
# Count how many
#times that character appears in the string using a loop.
# (Do not use any built-in functions)
# Example:
#Enter string: banana
#Enter character to search: a
#Output:
#'a' appears 3 times """

# text = input("enter your string : ")
# target = input("enter your target character : ")
# count = 0
# for ch in text:
#     if ch == target:
#         count += 1
#         print(ch)
# print(count)

"""Q9. Count Uppercase and Lowercase Letters
# Take a string as input and count how many uppercase letters
# and how many lowercase letters are present in it.
# Ignore spaces, digits and special characters.
#(Do not use isupper() / islower() or any string functions)
Example:
Input: "Hello World 2026!"
# Output:
# Uppercase letters: 2 (H, W)
# Lowercase letters: 8 (e, 1, 1, 0, 0, r, 1, d)"""

# text = input("enter your string : ")
# lower = 0
# lower_case = 'qwertyuioplkjhgfdsazxcvbnm'
# upper = 0
# upper_case = 'QWERTYUIOPLKJHGFDSAZXCVBNM'

# for ch in text:
#     if ch in lower_case:
#         lower += 1
#     elif ch in upper_case:
#         upper += 1
# print("lower cases are : ",lower)
# print("upper cases are : ",upper)


# text = input("enter your string : ")
# lower = 0
# lower_case = 'qwertyuioplkjhgfdsazxcvbnm'
# upper = 0
# upper_case = 'QWERTYUIOPLKJHGFDSAZXCVBNM'

# for i in text:
#     if 'a' <= i <= 'z':
#         lower += 1
#     elif 'A' <= i <= 'Z':
#         upper += 1
# print (lower)
# print(upper)


