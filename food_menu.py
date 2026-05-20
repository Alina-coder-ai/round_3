
food = ("pizza", "burger", "pasta", "salad", "biryani" )
user = input("Enter the food item you want to order: ")

if user in food:
    print(f"{user} is available on the menu.")
else:
    print("Sorry, we do not have that item on the menu.")
