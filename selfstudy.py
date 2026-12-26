""" 1) accept an integer and print hello world n times """

# n = int (input("Ebnter your number : "))
# for i in range(1,n+1):
#     print("Hello world")

"""2) print natural numbers upto n"""

# n = int(input("enetr your number : "))
# for i in range(1,n+1):
#     print(i)

# n = int (input("enter your number : "))
# for i in range(1,n+1):
#     print(i)

# n = int(input("Enter your number : "))
# for i in range(1, n+1):
#     print(i)

# n = int (input("enter any number"))
# for i in range(1,n+1):
#     print(i)

"""3) reverse for loop print n to 1"""

# n = int (input("enetr your number"))
# for i in range(n,0,-1):
#     print(i)

# n = int (input("enetr any number : "))
# for i in range(n,0,-1):
#     print(i)

# n = int (input("enter any number : "))
# for i in range(n , 0,-1):
#     print(i)

# n = int(input("enter any number: "))
# for i in range(n,0,-1):
#     print(i)


"""4) take a number as input and print its table """

# n = int(input("enter the no. whose table is to be print"))
# for i in range(1,11):
#     print(f"{n} * {i} = {n*i}")

# n = int(input("enter no. whose table is to be print"))
# for i in range (1,11):
#     print(n,"*",i,"=",n*i)

# n = int(input("enter any number : "))
# for i in range(1,11):
#     print(f"{n} * {i} = {n*i}")

# n = int (input("enter any number : "))
# for i in range(10,0,-1):
#     print(f"{n} * {i} = {n*i}")

"""5) summ upto n terms """

# n = int (input("Enter any number to sum : "))

# sum = 0
# for i in range(n+1):
#     sum = sum + i
# print(sum)

# n = int(input("enter any number : "))
# sum = 0
# for i in range (1,n+1):
#     sum+=i
# print(sum)


"""6) factorial of a number"""

# n = int(input("enetr whose factorial is needed : "))
# fact = 1
# for i in range(1, n+1):
#     fact = fact * i
# print(fact)

# n = int(input("enter any  number"))
# fact = 1
# for i in range(1,n+1):
#     fact = fact * i
# print(fact)

# n = int (input("enter any number : "))
# fact = 1
# for i in range(1,n+1):
#     fact *= i
# print(fact)

# n = int(input("enter any number : "))
# fact = 1
# for i in range(1,n+1):
#     fact *= i
# print(fact)

# n = int (input("enter any no. whose facotrial is needed : "))
# fact = 1
# for i in range(1,n+1):
#     fact = fact * i
# print(fact)

# n = int(input("enter any number : "))
# fact = 1
# for i in range(1,n+1):
#     fact*= i
# print (fact)

""" 7) print the sum of all even and odd numbers in a range seperately """

# n = int(input("enter any number : "))
# even_number = 0
# odd_number = 0

# for i in range(1,n+1):
#     if  i%2 == 0:
#         even_number += i
#     elif i%2 != 0:
#         odd_number += i
# print(f"sum of even no. is {even_number}")
# print(f"sum of odd no. is {odd_number}")


# n = int(input("enter any number : "))
# even_number = 0
# odd_number = 0

# for i in range(1,n+1):
#     if i%2 == 0:
#         even_number += i
#     elif i%2 != 0:
#         odd_number += i
# print(even_number ,"even")
# print(odd_number,"odd")

# n= int(input("enter any number : "))
# even_no = 0
# odd_no = 0
# for i in range(1,n+1):
#     if i%2 ==0:
#         even_no += i
#     elif i%2 != 0:
#         odd_no += i
# print("sum of even is",even_no)
# print("sum of odd is",odd_no)

# n = int (input("enter any number : "))
# evenno = 0
# oddno = 0
# for i in range(1,n+1):
#     if i%2 == 0:
#         evenno += i
#     elif i%2 != 0:
#         oddno += i
# print(evenno)
# print(oddno)

""" 8) print all the numbers which are either divisible by 3 or 5"""

# n = int(input("enter any number : "))

# for i in range(1,n+1):
#     if i%3 == 0 or i%5 == 0:
#         print(i)

# n = int(input("enter any number : "))
# for i in range(1,n+1):
#     if i%3 == 0 and i%5 == 0:
#         print(i)

# n = int(input("enter any number : "))
# for i in range(1,n+1):
#     if i%4 == 0 or i%5 == 0:
#         print(i)

""" 9) print all the factor of number"""

#n = int(input("enter a number : "))
# for i in range(1,n+1):
#     if n%i == 0:
#         print(i)

# n = int(input("enter a number : "))
# for i in range(1,n+1):
#     if n%i == 0:
#         print(i)

# n = int (input("enter a number : "))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i)

# n = int (input("enter any number : "))
# for i in range(1,n+1):
#     if n%i == 0:
#         print(i)

""" print the sum of all the factors of a number
 e.g. 50 - 1+2+5+10+25 but not 50 = 43 """

# n = int(input("enter any number : "))
# sum = 0
# for i in range(1,n//2 +1): # 50//2 to avoid 50 and +1 to access 25 otherwise it excludes 25
#     if n%i == 0:
#         sum += i
# print(sum)

# n = int(input("enter any number : "))
# sum = 0
# for i in range (1,n//2 +1):
#     if n%i == 0:
#         sum+=i
# print(sum)

# n = int(input("enter a number : "))
# sum =0
# for i in range(1,n//2 +1):
#     if n%i == 0:
#         sum += i
# print(sum)

""" check for prime """
# n = int (input("Enter a number : "))
# count =0
# for i in range(1,n+1):
#     if n%i == 0:
#         count += 1
# if count <= 2:
#     print("yes its a prime no.")
# else :
#     print("Composite no.")

# n = int(input("enter any number : "))

# for i in range(2, n//2 + 1):
#     if n%i == 0:
#         print("composite no.")
#         break 
# else:
#     print("its a prime no.")

# n = int (input("enter a number : "))

# for i in range(2,n//2 +1):
#     if n % i == 0:
#         print("composite no.")
#         break
# else:
#     print("prime no.")

# n = int(input("enter a number : "))
# count = 0
# for i in range(1,n+1):
#     if n%i == 0:
#         count += 1
# if count > 2:
#     print("composite no.")
# else:
#     print("prime no")

# n = int (input("enter a number : "))
# count = 0
# for i in range(1,n+1):
#     if n%i == 0 :
#         count+=1
# if count<=2:
#     print("prime no.")
# else:
#     print("composite no.")

# n = int(input("enter a number : "))
# for i in range(2,n//2 +1):
#     if n%i == 0:
#         print("composite no.")
#         break
# else :
#     print("prime no.")

""" While loop """

""" Q 1) for sum of all the digits (above code ka sum)"""

# n = int(input("enter a number : "))
# sum = 0
# while n>0:
#     print(n%10)
#     sum = sum + (n%10)
#     n = n//10
# print(sum)

# n = int (input("Enter a number : "))
# sum =0
# while n>0:
#     sum = sum + n%10
#     n = n//10
# print(sum)

# n = int (input("Enter a number : "))

# while n>0:
#     print(n%10)
#     n=n//10

# n = int(input("Enter a number : "))
# sum = 0
# while n>0:
#     z = n%10
#     print(z)
#     sum = sum + z
#     n = n//10
# print(sum)

""" Print the number in reverse order """

# n = int(input("enter a number : "))
# rev = 0
# while n>0: 
#     rev = rev*10 + n%10
#     n = n//10
# print(rev)

# n = int(input("Enter a number : "))
# rev = 0 
# while n>0:
#     rev = rev*10 + n%10
#     n = n//10
# print(rev)

""" strong number -e.g. 145 = 1! + 4! + 5! = 145 """

# n = int(input("enter a number : "))
# sum = 0
# copy = n
# while n>0:
#     z = n%10
#     fact = 1
#     for i in range(1,z+1):
#         fact = fact * i
#     sum = sum + fact
#     n = n//10
# #print(sum)
# if sum == copy:
#     print("yes its a strong number")
# else:
#     print("not a strong no.")


n = int (input("enter a number"))
sum = 0
copy = n
while n>0:
    z = n%10
    fact = 1
    for i in range(1,z+1):
        fact = fact * i
    sum = sum + fact
    n = n//10
print(sum)
if copy == sum:
    print("strong number")
else:
    print("not a strong number")



