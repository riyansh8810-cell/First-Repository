age = int(input("Enter your age: "))
income = int(input("Enter your monthly income: "))
credit_score = int(input("Enter your credit score: "))
allow = True
if age <= 20 or age >=66 :
    print("You cannot get any card at this age.")
if income < 25000 :
    print("you cannot get any card with this income.")
if credit_score < 700 :
    print("You cannot get any card with this credit score.")
if age > 20 and age < 66 and income >= 60000 and credit_score >= 780 :
    print("Congractulations! you got a Platinum Card.")
elif age > 20 and age < 66 and income >= 25000 and credit_score >= 700 :
    print("Congractulations! you got a Gold Card.")
