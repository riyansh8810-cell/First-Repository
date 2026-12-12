class Addition:

    # Constructor
    def __init__(self):
        self.a = 0
        self.b = 0
        self.sum = 0

    # Method to input numbers
    def getdata(self):
        self.a = int(input("Enter first number: "))
        self.b = int(input("Enter second number: "))

    # Method to add numbers
    def calculate(self):
        self.sum = self.a + self.b

    # Method to display result
    def display(self):
        print("First number:", self.a)
        print("Second number:", self.b)
        print("Sum of two numbers:", self.sum)


# Creating an object
obj = Addition()

# Calling methods
obj.getdata()
obj.calculate()
obj.display()