""" While loop """

# a = 0
# while True:
#     print(a)
#     a +=1

# a = 0 
# while a<= 1000:
#     print(a)
#     a += 1

""" How to separate digits without using string
 n = 154 

print(n%10) # use separate digits , gives answer as last digit
n=n // 10
print(n%10)
n=n // 10
print(n%10)
n=n // 10
print(n%10) # it will give 0 always in last"""


# n = int (input("Enter your number : "))
# while n > 0:
#     print(n%10)
#     n = n // 10

""" for sum of all the digits (above code ka sum) """

# n = int (input("Enter your number : "))
# sum = 0
# while n > 0:
#     sum = sum + n%10
#     n = n // 10
# print (sum)

""" Print the number in reverse order """
# n = int(input("Enter your number : "))
# rev = 0
# while n > 0:
#     rev = rev*10 + n%10
#     n = n//10
# print (rev)


""" print the number in reverse and check for pallindrome """

n = int(input("Enter your number : "))
copy = n # jab while me n>0 likhege to vaha n destroy ho jayega ie. vo 0 ho jayega isliye n ki copy store karna padegi 
rev = 0
while n > 0:
    rev = rev*10 + n%10
    n = n//10 # yaha n 0 ho jayega last me to isliye copy use karte h n ki

if n == rev:
    print("palindrome")
else :
    print("not a palindorme")


""" strong number -e.g. 145 = 1! + 4! + 5! = 145 """

# n = int(input("Enter any number : "))
# sum = 0
# copy = n
# while n > 0:
#     z = n%10 
#     fact = 1
#     for i in range(1,z+1):
#         fact = fact * i
#     sum = sum + fact
#     n = n//10
# #print(sum)
# if sum == copy:
#     print("it is a strong number ")
# else:
#     print("not a strong number")

""" find all the digits that are prime in a number """
# n = int(input("Enter any number : "))
# while n>0:
#     z = n%10
#     if z == 3 or z == 5 or z==2 or z==7:
#         print(z)
#     n = n//10


""" Find all the prime numbers in a range from 1-a"""

# a = int(input("tell your range :- "))
# for j in range(2,a+1): # 2 se isliye kyoki 1 prime no. nhi hota h
    
#     for i in range(2,j//2 +1):
#         if j%i == 0:
#             #print("not a prime number")
#             break
#     else:
#         print(j)        


""" Hw - print all the strong numbers in a range (1-n)"""

a = int(input("enter a number : "))
for j in range(1,a+1):
    n = j
    copy = n
    sum = 0
    while n>0:
        z = n%10
        fact = 1
        for i in range(1,z+1):
            fact = fact * i
        sum = sum + fact
        n = n//10
    if sum == copy:
        print(copy)
        




