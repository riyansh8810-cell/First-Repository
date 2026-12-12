class Parent:
    def __init__(self):
        self.name = "MITS"
    def show(self):
        print(self.name)
class child(Parent):
    def __init__(self):
        self.score = 90
    def Show(self):
        print(self.score)
child().Show()
                 