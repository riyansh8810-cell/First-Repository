class Addition:

    def getdata(self, a, b):
        self.a = a
        self.b = b

    def calculate(self):
        self.result = self.a + self.b

    def display(self):
        print("First number:", self.a)
        print("Second number:", self.b)
        print("Sum:", self.result)


# First object
obj1 = Addition()
obj1.getdata(10, 20)
obj1.calculate()
obj1.display()

# Second object
obj2 = Addition()
obj2.getdata(30, 40)
obj2.calculate()
obj2.display()