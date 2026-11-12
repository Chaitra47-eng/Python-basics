
from Inheritence import parent
class child2(parent):
    c = 30
    def __init__(self,p,r):
        super().__init__(p)
        self.r = r
        def meth_c2(self):
            self.meth_p()
            print("I am a chaild class2")
            print(f"c:{child2.c},r:{self.r}")
obj_c2 = child2("p","c2")
obj_c2.meth_c2()