class A:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def add(self):
        return self.a + self.b
    def sub(self):
        return self.a - self.b
    def mul(self):
        return self.a * self.b
    def div(self):
        return self.a / self.b

x = int(input("Enter your first number: "))
o = input("Enter your operator (+,-,x,/): ")
y = int(input("Enter your second number: "))
ob = A
if o == "+":
    print(ob.add(x,y))
elif o == "-":
    print(ob.sub(x,y))
elif o == "x":
    print(ob.mul(x,y))
elif o == "/":
    print(ob.div(x,y))

    
        