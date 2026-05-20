
print("Welcome to Electronics Shop")
shoping = ("You can buy here laptop, smartphone, tablet, and accessories.")
print(shoping)
amount = int(input("Enter the amount you have: "))
if amount >= 30000:
    print("you can buy a laptop.")
elif amount >= 25000:
    print("you can buy a smartphone.")
elif amount >= 20000:
    print("you can buy a tablet.")
else: 
    print("you cannot buy any electronic device.")
