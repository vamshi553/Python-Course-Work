'''
sales = int(input("Enter the Sales:"))
if sales>1000:
    print("Display the Best Seller tag")



eligible = input("Eligible Account:")
verified = input("Meta Verified Subscription:")
if eligible == "True" and verified == "True":
    print("Verified Badge Granted")


status = input("Is it Raining outside:")
if status == "True":
    print("Extra Rain Charges Applied")


credentials = ('admin','admin@123')
uname = input("Username:")
password = input("Password:")
if (uname,password)== credentials:
    print("Login Successful")
else:
    print("Invalid credentials")



t=('Laptop','Mobile','Watch')
print('Available products:Laptop\nMoblile\nWatch')
product=input("Enter the Product name:")
if product in t:
    print("Product Found")
else:
    print("Product Not Found")


bill = int(input("Enter the Bill:"))
if bill>99:
    print("Final Bill Amount:", bill)
else:
    print("Final Bill includes delivery Charges:", bill+30)
'''

budget = int(input("Enter the budget:"))
if budget>10000:
    print("Plan: Trip")
elif budget>5000:
    print("Plan: Resort Stay")
elif budget>3000:
    print("Plan: Movie and Dinner")
elif budget>1000:
    print("Plan: Cafe and Shopping")
elif budget>

