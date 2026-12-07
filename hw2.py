balance = int(input("Enter the balance of your account: "))
withdraw = int(input("Enter the amount you would like to withdraw: "))
amount = balance - withdraw
if amount < -10000 :
    print("The account balance cannot be less than -10000 ")
else:
    print("The money is withdrawn and the remaining balance is: ",amount)