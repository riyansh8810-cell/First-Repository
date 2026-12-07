deposit = int(input("Enter the amount you would like to deposit: "))
bouns = 0
if deposit >= 50000:
    bonus = deposit * 0.01
    print("You recieved a bonus of 1 percent from your deposit i.e.: ",bonus)
    deposit = deposit + bonus
    print("So therefore the final amount deposited is: ",deposit)
elif deposit >= 20000:
    bonus = deposit * 0.005
    print("You recieved a bonus of 0.5 percent from your deposit i.e.: ",bonus)
    deposit = deposit + bonus
    print("So therefore the final amount deposited is: ",deposit)
else : 
    print("The amount deposited to your account is: ", deposit)  