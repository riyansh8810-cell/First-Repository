class A:
    def show1(self):
        print("This is class A!")
class B(A):
    def show2(self):
        print("This is class B!")
class C(A):
    def show3(self):
        print("This is class C!")
class D(B,C):
    def show4(self):
        print("This is class D!")
obj = D()
obj.show1()
obj.show2()
obj.show3()
obj.show4()

