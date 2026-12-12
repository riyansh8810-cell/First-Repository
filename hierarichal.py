class Father:
    def show1(self):
        print("Father class")
class Son1(Father):
    def show2(self):
        print("First son class!")
class Son2(Father):
    def show3(self):
        print("Second son class!")
class Daughter(Father):
    def show3(self):
        print("Daughter class!")
s1 = Son1()
s2 = Son2()
d = Daughter()
s1.show1()
s1.show2()
s2.show1()
s2.show3()
d.show1()
d.show3()