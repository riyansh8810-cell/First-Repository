account_number = 1001
pin = 7788
balance = 150000
acc = int(input("Enter your account number: "))
pin_ = int(input("Enter Your pin: "))
if acc == account_number and pin_ == pin :
    print("Your balance is:", balance)
    choice=input("Would you like to deposit or withdraw or transfer or nothing : ")
    if choice == "deposit":
        deposit = int(input("Enter the amount you would like to deposit:"))
        new_balance = balance + deposit
        print("Your new balance is: ",new_balance)
    elif choice == "withdraw":
        withdraw = int(input("Enter the amount you would like to withdraw:"))
        new_balance = balance - withdraw
        print("Your new balance is: ",new_balance)
    elif choice == "transfer":
        transfer = int(input("Enter the amount you would like to transfer:"))
        new_balance = balance - transfer
        print("Your new balance is: ",new_balance)
    elif choice == "nothing":
        print("So there was no change in your account, therefore your balance remains:", balance)
    else:
        print("Invalid Code")
elif acc == account_number and pin_ != pin :
    print("Wrong Pin")
else:
    print("Account not found.")


