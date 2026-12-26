unit = int (input("Enter the unit that you have consumed : "))

if unit <= 100:
    bill = unit*5

elif unit <= 200:
    bill = unit*7

else:
   bill = unit*10

# check for discount
if bill > 2000:
    discount = bill * (10/100)
else:
    discount = 0
final_bill = bill - discount
print("Total bill : ", bill)
print("discount :", discount)
print("final_bill :",final_bill)
     