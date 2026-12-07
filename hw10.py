age = int(input("Enter your age: "))
interest = int(input("Enter your yearly interest: "))
if age < 41 and interest >= 40000:
    tds = interest * 0.1
    net_interest = interest - tds
    print("You dot a TDS of: ", tds)
    print("TDS is deducted on the whole interest,Therefore your net interest is: ",net_interest)
if age > 41 and interest >= 50000:
    tds = interest * 0.1
    net_interest = interest - tds
    print("You dot a TDS of: ", tds)
    print("TDS is deducted on the whole interest,Therefore your net interest is: ",net_interest)