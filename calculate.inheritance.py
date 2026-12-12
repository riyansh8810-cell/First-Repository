class Addition:
    def get_addition(self,a,b):
        print("Addition",a+b)
class Multiplication:
    def get_mul(self,a,b):
        print("Multiply",a*b)
class Calculator(Addition,Multiplication):
        pass
c = Calculator()
c.get_addition(10,20)
c.get_mul(10,20)