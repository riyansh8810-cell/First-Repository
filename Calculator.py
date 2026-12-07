num1 = int(input("Enter your first Number:"))
operator = input("Enter your operator (+,-,*,/,**,//):")
num2 = int(input("Enter your second Number:"))
if operator == "+":
    print(num1+num2)
elif operator == "-":
    print(num1-num2)
elif operator == "*":
    print(num1*num2)
elif operator == "/":
    print(num1/num2)
elif operator == "//":
    print(num1//num2)
elif operator == "**":
    print(num1**num2)
else:
    print("Invalid Operator")