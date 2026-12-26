"""Q4. Sum of Odd Numbers from 1 to N
# Take an integer Mas
#input and calculate the sum of all odd numbers from 1 to N.
# Example:
# Input: 10
# Output: 25
# (Explanation: 1+3+5+ 7 + 9 = 25)"""

# n = int(input("Enter the number"))
# sum = 0
# for i in range(1,n+1):
#     if i%2 != 0:
#         sum = sum + i
# print(sum)  

# Q6. Count Vowels in a String
#
# Take a string as input 
# and count how many vowels (a, e, i, o, u) are present in it.
# Check both lowercase and uppercase 
# vowels without using any string functions.
# Example:
# Input: "AbhiSHEK"
# Output:
# Total vowels: 3  (A, i, E)

# vowel = input("Enter your text : ")
# vowel_count = 0
# for ch in   

# text = "Abhishek"
# for ch in text:
#     print(ch)

# for i in range (len(text)):
#     print(text[i]) # for indec

text = "Abhishek"
count = 0
for i in text:
    if i in 'aeiouAEIOU':
        count = count + 1
print (count)