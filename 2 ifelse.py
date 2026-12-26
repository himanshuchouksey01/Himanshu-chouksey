""" Phase - 2 : Control flow Statements
types -> if-else , loops , Functions """

#  if - else and elif
# age = int(input(" Tell your age : "))
# if age >= 18:
#      print (" you are eligible for voting ")
# else:
#      print("you are not eligible for voting")
 
""" take 2 inputs a and b and find the greater number 

a = int(input("Enter 1st number :"))
b = int(input("Enter 2nd number :"))
if a>b :
    print(a,"is greater than",b)
elif a==b:
    print(a,"is equal to ",b)
else: 
    print(f"{b} is greater than {a}" )  
      
OR  """

# a = int(input("Enter 1st number :"))
# b = int(input("Enter 2nd number :"))
# if a>b :
#     print(a,"is greater than",b)
# elif b>a:
#     print(b,"is greater than ",a)
# else: 
#     print(a,"is equal to ",b)

""" Q if wallet found and only 1 note in it is likely
10 -> kurkure
20 -> chocobar
100 -> momos
500 -> party """

money = int(input("Tell the value of note : "))

if money == 10:
 print(" I will have kurkure")
elif money == 20:
 print(" I will have Chocobar")
elif money == 100:
 print(" I will have momos")
else:
 print(" I will host a party")

""" Questions """
# 1. take 3 int inputs and check and print the results
# - all are equal
# - any of two are equal .

# a = int(input("Enter 1st  number : "))
# b = int(input("Enter 2nd  number : "))
# c = int(input("Enter 3rd  number : "))

# if (a==b and b==c and c==a ): # we can use only ""a==b and b==c"" or ""a==b==c""
#     print("All numbers are equal")
# elif( a==b or b==c or c==a):
#     print("any two of them are equal")
# else:
#     print("no numbers are equal")

# 2. accept the gender from the user as char and print the respective greeting message like good morning sir/ mam

# gender = str(input("Enter your gender (M or F) : "))
# if gender == "M":
#     print("Good morning Sir ! ")
# else:
#     print("Good morning mam ! ")

""" each character have their unicodes - A has 65 , B has 66 ..... Z has 90
similarily -> a has 97 , b has 98 , z has 122
similarily -> 1 has 49 , 2 has 50 ,... 11 has no unicode since not a string

print("A" == "B") # false ans bcz have diff. unicodes
print("Hello" == "Hello") # True ans bcz same unicode
print("Hello" == "hello") # false bcz H and h have diff. unicodes
print("Hello" < "hello") # true bcz Hello has H with less value of unicode than h
""" 

# 3. Extend the previous prog. and handle the wrong inputs
# gender = (input("Enter your gender (M or F) : "))

# if gender == "M" or gender == "m":
#      print("Good morning Sir ! ")
# elif gender == "F" or gender == "f":
#      print("Good morning mam ! ")
# else:
#      print("Good morning LGBTQ")

# 4. Accept name and age from the user. Check if the user is a valid voter or not.
#   Vaid - Hello Shery, You are a valid voter.
#   Invalid - Sorry Shery, you can't cast the vote.
# Part 2 - Print after how many years the user will be eligible

# age = int(input(" Tell your age : "))
# name = input("Enter your Name : ")
# a = 18-age
# if age >= 18:
#      print (name,"are eligible for voting ")
# else: 
#       print(name,"are not eligible for voting , but you can vote after",a,"years")


# 5. Accept a year and check if it a leap year or not
#  (google to find out what's a leap year)

""" to check for a leap year"""
""" century year -> (% by 400)                Normal years -(% by 4)"""
year = int(input("Enter the year : "))

if year %100 == 0 and  year %400 == 0 : # is a century bcz remainder is 0 and if also
# remainder is 0 when divide by 400 so year is a leap year.
    print("Leap year ")
elif year %100 != 0 and year %4 ==0 :
    print("leap year")
else:
    print("not a leap year")

# 5. Accept a year and check if it a leap year or 
# not (google to find out what's a leap year)

# year = int(input("Enter the year"))
# if year % 4 == 0:
#     print("leap year")
# elif year % 100 == 0:
#     print(" not a leap year")
# elif year % 400 == 0 :
#      print("leap year")
# else:
#     print('not a leap year')

# #2
# if (year %4 == 0 and year % 100 != 0) or (year % 400 == 0 ):
#     print("leap year")
# else:
#     print('not a leap year')

""" take the hour (0to23) from the user and print a greeting like good morning / afternoon / evening / night"""

# time = int(input("Enter the hour from 0 to 23 : "))

# if time < 0 or time > 23: #invalid condn pehle hi likhdo taki vo pehle hi execute ho jaye
#     print("invalid hour")
# elif time >= 5 and time < 12: # or time >= 5 and time =< 11:
#     print("Good Morning")
# elif time >= 12 and time < 16:
#     print("Good Afternoon")
# elif time >= 16 and time < 20:
#     print("Good Evening")
# else:
#     print ("Good Night") 

""" take 3 no. from the user and print the largest one without usinh max()
if all 3 are = then print all are equal """

a = int(input (" Enter 1st Number"))
b = int(input (" Enter 1st Number"))
c = int(input (" Enter 1st Number"))

if a==b and b==c :
    print ("All three are equal")
elif a > b > c:
    print ( a,"is greater than ",b,"and",c)
elif b > a > c:
    print ( b,"is greater than ",a,"and",c)
elif c > a > b:
    print ( c,"is greater than ",a,"and",b) 


""" Problem 3: Login Check

The correct username is 'admin and the correct password is '1234.

Input
Both correct
Username correct, password wrong
Anything else

| Output
Login successful
Wrong password
User not found

IMP point:
This is a NESTED IF. The password is checked only after the username is correct.
"""

username = input(" Enter your username")
password = input(" Enter your password")

if username == "admin" and password == "1234":
    print("login Succsessfully")
else:
    print("Wrong username or password")
