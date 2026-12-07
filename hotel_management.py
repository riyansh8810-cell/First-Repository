import random
deluxe = 25
super_deluxe = 15
family_suite = 10
total_rooms = super_deluxe + family_suite + deluxe
print("Welcome To our Hotel!")
check_in = True
bill = 0
while total_rooms > 0 and check_in == True:
    name = input("Name of the Guest: ")
    phone_number = int(input("Enter the contact no. of the Guest: "))
    people = int(input("Number of people in the family: "))
    category = input("The category of the Room in which the Guest would like to stay: ")
    while True:
        if people > 3 and category == "deluxe" :
            print("More than 3 people will reuire a higher room category")
            category = input("The category of the Room in which the Guest would like to stay: ")
        elif people > 5 and category == "deluxe" or category == "super deluxe" :
            print("More than 5 people will reuire a higher room category")
            category = input("The category of the Room in which the Guest would like to stay: ")
        elif people > 7 :
            print("More than 7 people will reuire more than 1 room")
            category = input("The category of the Room in which the Guest would like to stay: ")
        if category == "deluxe" and people <=3 :
            break
        elif category == "super deluxe" and people <=5 :
            break
        elif category == "family suite" and people <=7 :
            break
    nights = int(input("Number of nights the Guest wants to stay: "))
    if category == "deluxe" :
        bill = nights * 5000
        deluxe -= 1
        if bill > 10000:
            discount = bill * 0.05
            bill = bill - discount
        print("The Bill of the Guest is: ", bill)
        print("The deluxe rooms remaining are: ", deluxe)
    elif category == "super deluxe" :
        bill = nights * 10000
        super_deluxe -= 1
        if bill > 20000:
            discount = bill * 0.05
            bill = bill - discount
        print("The Bill of the Guest is: ", bill)
        print("The super deluxe rooms remaining are: ", super_deluxe)
    elif category == "family suite" :
        bill = nights * 20000
        family_suite -= 1
        if bill > 40000:
            discount = bill * 0.05
            bill = bill - discount
        print("The Bill of the Guest is: ", bill)
        print("The family suites remaining are: ", family_suite)
    total_rooms = super_deluxe + family_suite + deluxe
    print("The total rooms remaining are: ", total_rooms)
    choice = input("Do you want to check in more Guests (yes/no): ")
    if choice == "yes":
        check_in = True
    else:
        check_in = False




