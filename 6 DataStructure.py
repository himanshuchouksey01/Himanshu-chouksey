""" Phase - 3 , Data Structures : List , Tuple , Set , Dictionary """

""" Data structure is used to store multiple elements at the same time in a structured form """

""" List """
# syntax of List :

# l = [12,15,14,69,36,95,45,40]
# print(l)

# Superpowers of List 

# 1. Heterogeneous Nature : a list can store any kind of data type at the same time e.g.
# a = [12,32.4,"hello",True,[1,2,3],(1,2,3),print("hello")] 

""" Ordered """

# a = [10,20,30,40,50]
# print(a[0:3])    # to print 10,20,30 (you can use slicing )

""" Mutable """ # (you can change any value of list but you cant change a single element of a string only)

# s = "HeLLO"
# s[1] = "E"  (not possible in string)

# a = [10,20,3,40,50]

# a[2] = 30
# print(a)

""" Duplicates """  
# List can Store duplicate items

# a = [12,12,12,12,12] # can store duplicate value

""" List Traversing """

a = [10,20,30,40,50]

# method 1 -> traversing over elements

# for i in a:
#     print(i)

# method 2 -> iterating over index 

# for i in range(len(a)): # len(a) is automaticaly of stop and starting is default from 0 , no steps required
#     #print(a[i])
#     print(f"{i} -> {a[i]}")


"""date = 23/12/2026"""

"""append""" # kisi bhi value ko last me add karna
# a= [10,20,30,40]
# a.append("hello")
# print(a)

"""clear"""
a= [10,20,30,40]
a.clear()
print(a)

"""copy"""
a= [10,20,30,40]
b = a         # b is the reference copy
b[0]= 1000
print(a)


a= [10,20,30,40]
b = a.copy()         # b is the shallow copy
b[0]= 1000
print(a)

"""count"""
a= [10,20,30,40,10,50,10,10]
print(a.count(10))

"""extend()""" # puri ki puri list ya iterable jo jod dega
a= [10,20,30,40]
a.extend(range(100,1001,100))
print(a)

a= [10,20,30,40]
a.extend("hello")
print(a)

a= [10,20,30,40]
a.append([1,2,3])
print(a)

""" index"""
a= [10,20,30,40]
print(a.index(10))  #print isliye kar rahe kyuki value retirn hogi


a= [10,20,30,40]
print(a.index(40))

"""insert"""

a= [10,30,40, 50]
a.insert(1,20)
print(a)

"""pop""" #remove the value  from specific position
a= [10,20,30,40 ,50,200]
a.pop()
print(a)



a= [10,20,30,40 ,50,200]
print(a.pop(2))

"""remove"""
a= [10,20,30,40 ,50,200]
a.remove(200)
print(a)

"""reverse"""
a= [10,20,30,40 ,50,200]
a.reverse()
print(a)

"""sort"""#assending order me arrange ho jaygi
a= [10,40,30,20 ,50,200]
a.sort()
print(a)

a= [10,40,30,20 ,50,200]
a.sort(reverse= True)
print(a)


"""Q.1) print list element in reverse order"""
#   [ 0 ,1 ,2 ,3 ,4]  index
# a = [10,20,30,40,50]
# #a.reverse use nhi karna hai

# for i in range(len(a)-1,-1,-1):
#     print(a[i])   #agar print(i) likha to sirf index print hoge



"""puri list ulti print karna hai"""
# a = [10,20,30,40,50]
# b = []

# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# print(b)


"""Q.2) palindrome list"""

# a = [20,10,30,40,30,10,20]  
# b= []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# if a==b:
#     print("palindrome list")
# else:
#     print("not palindrome list")
 


# a = [20,10,30,40,10,20]  
# b= []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# if a==b:
#     print("palindrome list")
# else:
#     print("not palindrome list")
    
"""two pointer index/loop question"""
# a = [10,20,30,30,20,10] 
# v = len(a)-1 

# for i in range(0,len(a)//2):
    # print(a[i])

    # print(a[v])
    # v = v-1

a = [10,20,30,30,20,10] 
v = len(a)-1 

for i in range(0,len(a)//2):
    if a[i]==a[v]:
        v = v-1
    else:
        print("not a palindrome ")
        break
else:
    print("palindrome ")


""" Date - 24/12/26"""

# Mean of List Elements
# Calculate the average of all elements in a list.
# Example:
# Input: [10, 20, 30, 40],
# Output: Mean - 25.0

list = [10, 20, 30, 40]
n = len(list)
sum = 0

for i in list:
    sum += i 
print(f"mean is {sum/n}")

""" WAP to remove duplicate elements from a  list while keeping the main elemnt single time only 
input : [1,2,3,1,4,2]
output : [1,2,3,4,]  (dont use set() )"""

num = [1,2,3,4,5,4,5]
res = []       # result
for n in num:
    if n not in res:
        res.append(n)
print(res)
