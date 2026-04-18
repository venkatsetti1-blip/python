class parent:
    def show(self):
        print("parent")

class child1(parent):
    def venky(self):
        print("venky")

class child2(parent):
    def hari(self):
        print("hari")

c1=child1()
c2=child2()
c1.venky()
c2.hari()                        