class Father:
    def show1(self):
        print("Dad class!")
class Mother:
    def show2(self):
        print("Mom class!")
class Son(Father,Mother):
    def show3(self):
        print("Son class!")
onj = Son()
onj.show1() 
onj.show2()
onj.show3()   