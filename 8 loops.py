""" print the sum of all even and odd numbers in a range seperately """
# n = int(input("Enter any number : "))

# even_sum = 0
# odd_sum = 0 

# for i in range(1,n+1):
#     if i%2 == 0:
#        even_sum = even_sum + i
#     else:
#         odd_sum = odd_sum + i
# # print("sum of even no. is ",even_sum , "and your odd sum is ",odd_sum)    OR
# print(f"sum of even no. is {even_sum} and your odd sum is {odd_sum}")

""" print all the numbers which are either divisible by 3 or 5 
n = int(input("Enter any number : "))
for i in range(1,n+1):
    if i % 3 ==0 or i % 5==0 :
       print(i)"""

""" print all the factor of number """
# n = int(input("Enter any number : "))
# for i in range (1,n+1):
#     if n%i ==0:
#         print(i)

""" check for prime"""
# n = int(input("Enter any number : "))
# count = 0
# for i in range (1,n+1):
#     if n%i ==0:
#        count = count + 1
# if count == 2:
#        print("your no. is prime")
# else:
#      print("not prime") 

n = int(input("Enter any number : "))
for i in range (1,n+1):
    if n%i ==n and n%i == 0:
        print(i)
    