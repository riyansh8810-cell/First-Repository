account_number = 1001
pin = 7788
acc = int(input("Enter your account number: "))
pin_ = int(input("Enter Your pin: "))
if acc == account_number and pin_ == pin :
    print("You balance is 100000")
elif acc == account_number and pin_ != pin :
    print("Wrong Pin")
else:
    print("Account not found.")