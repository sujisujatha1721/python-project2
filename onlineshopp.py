purchase=int(input("enter the amount:"))
if purchase>10000:
    print("20% Discount")
elif 5000<=purchase<=10000:
    print("10% Discount")
elif 2000<=purchase<=5000:
    print("5% Discount")
else:
    print("Discount not Provided")
          
