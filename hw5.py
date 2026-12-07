account_type = int(input("press 1 if the account is premium , 2 for Regular account and 3 for junior account : "))
if account_type == 1 :
    print("The maximum amount that you can withdraw is 50000 rupees")
if account_type == 2 :
    print("The maximum amount that you can withdraw is 20000 rupees")
if account_type == 3 :
    print("The maximum amount that you can withdraw is 10000 rupees")
withdraw = int(input("Enter the amount you would like to withdraw: "))
if account_type == 1 and withdraw <= 50000 :
    print("Approved")
elif account_type == 1 and withdraw > 50000:
    print("disapproved, as your maximum account limit is 50000 rupees." )
if account_type == 2 and withdraw <= 20000 :
    print("Approved")
elif account_type == 2 and withdraw > 20000:
    print("disapproved, as your maximum account limit is 20000 rupees." )
if account_type == 3 and withdraw <= 10000 :
    print("Approved")
elif account_type == 3 and withdraw > 10000:
    print("disapproved, as your maximum account limit is 10000 rupees." )
