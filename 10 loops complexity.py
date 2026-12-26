""" Approach 2 """

# n = int(input("enter your number : "))
# for i in range (2, n//2 +1):
#     if n%i == 0:
#         print("composite number")
#         break # break lagana zaruri h
# else:
#     print("prime number")

""" HCF of 2 numbers """
# a = int(input("enter 1st number : "))
# b = int(input("enter 2nd number : "))

# if a > b : # chhote no. ko hi check karege humesha kyoki vhi HCF deta h humesha 
#     for i in range(b,0,-1):
#         if a%i == 0 and b%i == 0:
#             print("HCF is ",i)
#             break # highest milne ke baad aage searching ki zarurat hi nahi h isliye break
# else:
#     for i in range(a,0,-1):
#             if a%i == 0 and b%i == 0:
#                 print(f"HCF is {i}")
#                 break 

""" LCM of 2 numbers """

a = int(input("enter 1st number : "))
b = int(input("enter 2nd number : "))

if a > b : # greater no. ko hi check karege humesha kyoki vhi LCM deta h humesha 
    for i in range(1,a+1):
        if a*i % b == 0 :
            print("LCM is ",a*i)
            break # highest milne ke baad aage searching ki zarurat hi nahi h isliye break
else:
    for i in range(1,b+1):
        if b*i % a == 0:
            print(f"LCM is {b*i}")
            break 
