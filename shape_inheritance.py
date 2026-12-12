class Shape:
    def get_dimensions(self,length,breadth):
        self.length = length
        self.breadth = breadth
class Rectangle(Shape):
    def get_area(self):
        area = self.length * self.breadth
        print("Area of your Rectangle is:",area)
a = Rectangle()
length = int(input("Enter Length of your Rectnagle: "))
breadth = int(input("Enter Breadth of yout Rectangle: "))
a.get_dimensions(length,breadth)
a.get_area()