amount = int(input("Enter the amount of loan you would like to take from the bank :"))
years = int(input("For how many years you would like to take the loan: "))
monthly_income = int(input("enter your monthly income: "))
if years <= 3:
    interest = 0.09
else:
    interest = 0.11
simple_interest = (amount + (amount * interest)) / (years * 12)
if simple_interest <= (0.4 * monthly_income) :
    print("Approved as the EMI is less than 40%")
else:
    print("disapproved as the EMI is more than 40%")