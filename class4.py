class Addition:

    # Method to accept five numbers
    def getdata(self, a, b, c, d, e):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        self.e = e

    # Method to calculate sum
    def calculate(self):
        self.result = self.a + self.b + self.c + self.d + self.e

    # Method to display numbers
    def display(self):
        print("First number:", self.a)
        print("Second number:", self.b)
        print("Third number:", self.c)
        print("Fourth number:", self.d)
        print("Fifth number:", self.e)
        print("Sum of five numbers:", self.result)
        print("------------------------")


# Creating first object
obj1 = Addition()
print("First Object")
obj1.getdata(10, 20, 30, 40, 50)
obj1.calculate()
obj1.display()

# Creating second object
obj2 = Addition()
print("Second Object")
obj2.getdata(15, 25, 35, 45, 55)
obj2.calculate()
obj2.display()

# Creating third object
obj3 = Addition()
print("Third Object")
obj3.getdata(100, 200, 300, 400, 500)
obj3.calculate()
obj3.display()

# Addition of results of all objects
total = obj1.result + obj2.result + obj3.result

print("Grand Total:", total)