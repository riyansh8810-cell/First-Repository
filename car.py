class Car:
    def __init__(self,brand,color,price):
        self.brand = brand
        self.color = color
        self.price = price
    def display(self):
        print("Brand:", self.brand)
        print("Color:", self.color)
        print("Price:", self.price)
brand = input("Enter brand of the car:")
color = input("Enter the color of the car:")
price = int(input("Enter the price of the car: "))

car1 = Car(brand,color,price)

brand = input("Enter brand of the car2:")
color = input("Enter the color of the car2:")
price = int(input("Enter the price of the car2: "))
        
car2 = Car(brand,color,price)
car1.display()
car2.display()        
