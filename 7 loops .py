""" accept an integer and print hello world n times 
n = int(input("Enter the number"))
for i in range(n): # if we use ( 1,n+1 ) in range it is also acceptable
    print("Hello world")"""

""" print natural numbers upto n 
for i in range (1,n+1):
    print(i)"""

""" reverse for loop print n to 1
n = int(input("Enter the number : "))
for i in range(n,0,-1):
    print(i)"""

""" take a number as input and print its table 
5 * 1 = 5
5 * 2 = 10

n = int (input("Enter the number whose table is to be print : "))
for i in range (1,11):
     print(f"{n} x {i} = {n*i}")"""

""" another"""
# n = int (input("Enter the number whose table is to be print : "))
# for i in range (n,n*10+1,n):
#     print(f"{n} x {i/n} = {i}")

""" summ upto n terms 
n = int(input("Enter the value till sum required"))
sum = 0
for i in range(1,n+1):
    sum = sum + i
#print("The sum is : ",sum)
print(f"The sum till {n} is {sum}") # agr for loop ke andar likh diya to n times print ho jayega""" 

"""# n = int(input("Enter the value whose factorial is required"))
# factorial = 1
# for i in range (1,n+1):
#      factorial = factorial * i
# print(f"your factorial is {factorial}") """