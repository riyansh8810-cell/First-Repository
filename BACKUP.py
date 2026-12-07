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
    people = int(input("Number of people in the family: "))
    category = input("The category of the Room in which the Guest would like to stay: ")
    nights = int(input("Number of nights the Guest wants to stay: "))
    if category == "deluxe" :
        bill = nights * 5000
        deluxe -= 1
        print("The Bill of the Guest is: ", bill)
        print("The deluxe rooms remaining are: ", deluxe)
    elif category == "super deluxe" :
        bill = nights * 10000
        super_deluxe -= 1
        print("The Bill of the Guest is: ", bill)
        print("The super deluxe rooms remaining are: ", super_deluxe)
    elif category == "family suite" :
        bill = nights * 20000
        family_suite -= 1
        print("The Bill of the Guest is: ", bill)
        print("The family suites remaining are: ", family_suite)
    total_rooms = super_deluxe + family_suite + deluxe
    print("The total rooms remaining are: ", total_rooms)
    choice = input("Do you want to check in more Guests (yes/no): ")
    if choice == "yes":
        check_in = True
    else:
        check_in = False
