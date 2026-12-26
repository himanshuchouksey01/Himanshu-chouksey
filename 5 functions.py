""" Functions """

# a = 121
# b = 523
# c = 721
# d = 767

# copy = a
# rev = 0
# while a>0:
#     rev = rev * 10 + a % 10
#     a = a//10
# if copy == rev :
#     print ("palindrome no.")
# else:
#     print("not a palindrome")

""" the problem is we cant use this code for multiple variables 
it can only use for (a) 
====================================================================
solution to this prioblem is function and lets see the syntax  """

# Inbuild functions.
# e.g. 
# print()
# input()
# int()
# float()

""" # User defined functions"""

# def hello(): # () ke andar parameters likhte h
#     print("hello how are you doing ? ")
# hello() # necessary to call the function
# hello()
# hello() # jitne baar hello() call karoge utne baar print statement execute hoga


# def palindrome(a):  # a is the parameter  
#     copy = a
#     rev = 0
#     while a>0:
#         rev = rev * 10 + a % 10
#         a = a//10
#     if copy == rev :
#         print ("palindrome no.")
#     else:
#         print("not a palindrome")

# a = 121  # a is the variable
# b = 253
# c = 565
# d = 897
# palindrome(a)  # a is the argument
# palindrome(b)
# palindrome(c)
# palindrome(d)

""" amnother eg"""
# def brother(name):
#     print(f"hello your name is {name} ")
# brother("Himanshu")


""" Parameters and arguments """ # you can have multiple arguments and parameters

# def addition(a,b,c):
#     print(f"your 3 numbers sum is {a+b+c}")

# addition(12,1,2)


""" Types of arguments 

# 1) Postional arguments """

# def info(name,age,number,email):
#     print(f"your name is{name}")
#     print(f"your age is{age}")
#     print(f"your number is{number}")
#     print(f"your email is{email}")

# # situation 1 -> you have to provide age first

# # you have default or keyword arguments
# info(age=23, name = "himanshu",number=7998764554,email="jhjhk@kh")
# info("himanshu",19,email="jhjhk@kh",number=7998764554)
# """ note : you can not use positional arguments after using keyword arguments"""

# # Situation 2 -> you dont have the number of one student
# # soln
# def info(name,age, email , number = None): # ek baar default bana diya to agla bhi default banana hi padega
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")

# info("himanshu",19,"himanshu@gmail.com",1354355)


""" Stack Memory"""

# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     print("hello4")

# hello1()


""" Return Keyword """ # return ke baad wali koi bhi line execute nhi gogi

# def hello():
#     print("How are you")
#     return"What is your name" # ye line hello() patrameter ko assign ho jayegi
#     return "what is your age" # ye line execute hi nhi hogi bcz return ek hi baat execute hota h
#                             # or vo as a full stop work karta h

# a = hello()
# print(a)

""" print numbers from 1-500
you can not use for and while loop
you cannot write print 500 times """

def number(n):
    if n==501:
        return None
    print(n)
    number(n+1)

number(1)

""" if """

def number(n):
    if n==501:
        return None
    number(n+1) # isme function khud ko hi call kar raha h to abhi print(n) execute nhi hoga vo stack me jayega 
    print(n)    # to backtracking hogi ab

number(1)


