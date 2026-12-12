print("Welcome to our Grocery Store")
print()
print("The list of Available items in our Store:>>>")
print()
print("1. Chips  ,  price : 50")
print("2. Coke  ,  price : 100")
print("3. Milk  ,  price : 150")
print("4. Curd  ,  price : 200")
print("Type the number of the item that you want to add in your cart or type 0 to stop shopping.")
print()
print("Your Cart:>>>")
total = 0
while True:
    choice = int(input("Enter your item: "))
    if choice == 1:
        cost = 50
        quantity = int(input("Enter the number of chips you would like to buy:"))
        price = quantity * cost
        total+=price
        print("The total price of your chips is: ",price)     
        ques = int(input("Press 1 to buy more items or 2 to stop shopping: "))
        if ques == 2:
            break
    elif choice == 2:
        cost = 100
        quantity = int(input("Enter the number of coke you would like to buy:"))
        price = quantity * cost
        total+=price
        print("The total price of your coke is: ",price)     
        ques = int(input("Press 1 to buy more items or 2 to stop shopping: "))
        if ques == 2:
            break
    elif choice == 3:
        cost = 150
        quantity = int(input("Enter the number of milk you would like to buy:"))
        price = quantity * cost
        total+=price
        print("The total price of your milk is: ",price)     
        ques = int(input("Press 1 to buy more items or 2 to stop shopping: "))
        if ques == 2:
            break
    elif choice == 4:
        cost = 200
        quantity = int(input("Enter the number of curd you would like to buy:"))
        price = quantity * cost
        total+=price
        print("The total price of your curd is: ",price)     
        ques = int(input("Press 1 to buy more items or 2 to stop shopping: "))
        if ques == 2:
            break
    total == price
print("The total price of your cart is: ", total)



