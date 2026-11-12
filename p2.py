# from Inheritence import parent
# class child(parent):
#     b = 30
#     def __init__(self,p,q):
#         super().__init__(p)
#         self.q = q
#     def meth2(self):
#         super().meth2()
#         print("I am a Child class")
#         print(f"b:{child.b},q:{self.q}")
# obj_c = child(100,200)
# obj_c.meth1()

# from Inheritence import Home_Appliance
# class Washing_Machine(Home_Appliance):
#     Home_Appliance_type = "Washing Machine"
#     def __init__(self,brand,color,price,load_type,capacity,Mode):
#         super().__init__(brand,color,price)
#         self.load_type = load_type
#         self.capacity = capacity
#         self.Mode = Mode
#     def details_Washing_Machine(self):
#         super().details_home_appliance()
#         print(f"Home Appliance:{Washing_Machine.Home_Appliance_type}")
#         print(f"Load_type:{self.load_type}")
#         print(f"Capacity:{self.capacity}")
#         print(f"Mode:{self.Mode}")
# obj = Washing_Machine("Samsung","Silver",23000,"Front","7-kg","Manual")
# obj.details_Washing_Machine()

# from Inheritence import parent1,parent2,parent3
# class child(parent1,parent2,parent3):
#     def __init__(self,p,q,r,s):
#         super().__init__(q)
#         parent2.__init__(self,q)
#         parent1.__init__(self,p)
#         parent3.__init__(self,r)
#         self.s = s
#     def meth_c(Self):
#         Self.meth_p1()
#         Self.meth_p2()
#         Self.meth_p3()
#         print("I am a  child class")
#         print(f"s:{Self.s}")
# obj_c = child("p1","p2","p3","c")
# obj_c.meth_c()

from Inheritence import parent
class child1(parent):
    b = 20
    def __init__(self,p,q):
        self.q = q
        super().__init__(p)
        def meth_c1(self):
            self.meth_p()
            print("I am a chaild class1")
            print(f"b:{child1.b},q:{self.q}")
obj_c1 = child1("p","c1")
obj_c1.meth_c1()



