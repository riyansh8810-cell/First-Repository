class Shape:
    def get_value(self,x):
        self.x = x
class Circle(Shape):
    def get_area(self):
        print("Circle Area:",3.14*self.x**2)
class Square(Shape):
    def get_area(self):
        print("Square Area:", self.x * self.x)
while True:
    choice = int(input("Press 1 for circle area and 2 for square area: "))
    if choice == 1: 
        circle = Circle()
        r = int(input("Enter Radius of your circle:"))
        circle.get_value(r)
        circle.get_area()
        break
    elif choice == 2:
        square = Square()
        a = int(input("Enter side of your square: "))
        square.get_value(a)
        square.get_area()
        break
    else:
        print("Invalid input")