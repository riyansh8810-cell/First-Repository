current = 5000
balance = int(input("Enter the balance of the account: "))
if balance < current :
    penalty = (current - balance) * 0.05
    print("The penalty on your account is : ",penalty)
    balance = balance - penalty
    print("The final balance of your account is : ", balance)