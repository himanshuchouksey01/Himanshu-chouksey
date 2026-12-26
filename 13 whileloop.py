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
        




