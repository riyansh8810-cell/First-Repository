def rec_area(a,b):
    area = a * b
    print(f"The area of your Rectangle is: ", area)
def cir_area(r):
    area = 3.14 * r * r
    print(f"the area if your circle is: ", area)
def tri_area(b,h):
    area = 0.5 * b * h
    print(f"The area of your triangle is: ", area)
def square_area(a):
    area =a * a
    print(f"the area if your square is: ", area)
print("Choose the shape you would like to calculate area of:>> ")
print("1 for rectangle")
print("2 for circle")
print("3 for triangle")
print("4 for square")
while True:
    choice = int(input("Enter your choice: "))
    if choice == 1:
        a = int(input("Enter the length of your Rectangle: "))
        b = int(input("Enter the width of your Rectangle: "))
        rec_area(a,b)
        z = True 
    elif choice == 2:
        r = int(input("Enter the Radius of you circle: "))
        cir_area(r)
        z = True
    elif choice == 3:
        b = int(input("Enter the base of your Triangle: "))
        h = int(input("Enter the height of your Triangle: "))
        tri_area(b,h)
        z = True
    elif choice == 4:
        a = int(input("Enter the side of your Square:  "))
        square_area(a)
        z = True
    else:
        print("Invalid Input")
        z = False
    if z == True:
        break

