#single level inheritance 
# class parent:
#     a = 90
#     def meth_p(self):
#         print("I am a parent class")
#         print(parent.a)

# class child(parent):
#     b = 20
#     def meth_c(self):
#         self.meth_p()
#         print("I am a child class with class variable value {child.b}")
# obj_p = parent()
# print(dir(obj_p))
# obj_p.meth_p()
# #obj_p.meth_c()

# obj_c = child()
# print(dir(obj_c))
# obj_c.meth_c()
# obj_p.meth_p()

#With using constructor
# class parent:
#     a = 10
#     def __init__(self,p):
#         self.p = p
#     def meth1(self):
#         print("I am a parent class")
#         print(f"a:{parent.a},p:{self.p}")

# class parent:
#     def meth1(self):
#         print("I am a Parent class")
# class child(parent):
#     def meth2(self):
#         self.meth()
#         print("I am a Child class")
# obj = child()
# obj.meth2()


# class parent:
#     def meth(self):
#         print("I am a Parent class")
# class child(parent):
#     def meth(self):
#         self.meth()
#         print("I am a Child class")
# obj = child()
# obj.meth()


# class parent:
#     def meth(self):
#         print("I am a Parent class")
# class child(parent):
#     def meth(self):
#         super().meth()
#         print("I am a Child class")
# obj = child()
# obj.meth()# first parent class executing then child cls execute 

# class parent:
#     def __init__(self,p,r):
#         self.p = p
#         self.r = r
# class child1(parent):
#     def __init__ (self,q,p):
#         self.q = q
#         self.p = p
# class child2(parent):
#     def __init__(self,p,r):
#         super().__init__(p,r)
# obj = child1()
# obj = child2()

#real time example
# class Home_Appliance:
#     type = 'Home_Appliance'
#     def __init__(self,brand,color,price):
#         self.brand = brand
#         self.color = color
#         self.price = price
#     def details_home_appliance(self):
#         print(f"Type of Appliance:{Home_Appliance.type}")
#         print(f"Brand:{self.brand}")
#         print(f"Color:{self.color}")
#         print(f"price:{self.price}")

# #Multi level Inheritance
# class person:
#     def __init__(self,name):
#         self.name = name
#     def display_person(Self):
#         print("Name:",Self.name)
# class Employee(person):
#     def __init__(self,name,salary):
#         super().__init__(name)
#         self.salary = salary
#     def display_Employee(Self):
#         Self.display_person()
#         print("Salary:",Self.salary)
# class Manager(Employee):
#     def __init__(self,name,salary,department):
#         super().__init__(name,salary)
#         self.department = department
#     def display_Manager(Self):
#         Self.display_Employee()
# #         print("Department:",Self.department)
# # obj = Manager("Chaitra",80000,"IT")
# # obj.display_Manager()

# #Multiple Inheritance
# class parent1:
#     a = 10
#     def __init__(Self,p):
#         Self.p = p
#     def meth_p1(self):
#         print("I am  a parent ")
#         print(f"a:{parent1.a},p:{self.p}")
# class parent2:
#     b = 20
#     def __init__(Self,q):
#         Self.q = q
#     def meth_p2(self):
#         print("I am  a parent ")
#         print(f"b:{parent2.b},q:{self.q}")
# class parent3:
#     c =30
#     def __init__(Self,r):
#         Self.r = r
#     def meth_p3(self):
#         print("I am  a parent ")
#         print(f"c:{parent3.c},r:{self.r}")

# class parent1:
#     def meth_p1(self):
#         print("I am a parent class1")

# class parent2:
#     def meth_p2(self):
#         print("I am a parent class2")

# class parent3:
#     def meth_p3(self):
#         print("I am a parent class3")
# class child(parent3,parent1,parent2):
#     def meth_c(self):
#         self.meth_p3()
#         self.meth_p1()
#         self.meth_p2()
#         print("I am a child class")
# obj_c = child()
# obj_c.meth_c()


# class parent1:
#     def meth_p1(self):
#         print("I am a parent class1")

# class parent2:
#     def meth_p2(self):
#         print("I am a parent class2")

# class parent3:
#     def meth_p3(self):
#         print("I am a parent class3")
# class child(parent3,parent1,parent2):
#     def meth_c(self):
#         super.meth_p3()
#         super.meth_p1()
#         super.meth_p2()
#         print("I am a child class")
# obj_c = child()
# obj_c.meth_c()


# class parent1:
#     def meth(self):
#         print("I am a parent class1")

# class parent2:
#     def meth(self):
#         print("I am a parent class2")

# class parent3:
#     def meth(self):
#         print("I am a parent class3")
# class child(parent3,parent1,parent2):
#     def meth(self):
#         parent3.meth(self)
#         parent1.meth(self)
#         parent2.meth(self)
#         print("I am a child class")
# obj = child()
# obj.meth()

#hirarchical Inheritance
# class parent:
#     a = 10
#     def __init__(self,p):
#         self.p = p
#     def meth_p(self):
#             print("I am a parent class")
#             print(f"a:{parent.a},p:{self.p}")

# class child1(parent):
#     b = 20
#     def __init__(self,p,q):
#         self.q = q
#         super().__init__(p)
#     def meth_c1(self):
#             self.meth_p()
#             print("I am a chaild class1")
#             print(f"b:{child1.b},q:{self.q}")
# obj_c1 = child1("p","c1")
# obj_c1.meth_c1()


# class child2(parent):
#     c = 30
#     def __init__(self,p,r):
#         super().__init__(p)
#         self.r = r
#     def meth_c2(self):
#             self.meth_p()
#             print("I am a chaild class2")
#             print(f"c:{child2.c},r:{self.r}")
# obj_c2 = child2("p","c2")
# obj_c2.meth_c2()

#Real-time example

# class Hospital:
#     hospital_name = "City Hospital"
#     def __init__(self,name):
#         self.name = name
#     def display(self):
#         print("Hosptal:",Hospital.hospital_name)
#         print("Employee:",self.name)
# class Doctor(Hospital):
#     departement = "Cardiology"
    
#     def show_doctor(self):
#         self.display()
#         print("Department:",Doctor.departement)

# class Nurse(Hospital):
#     departement = "Nursing"

#     def show_nurse(self):
#         self.display()
#         print("Department:",Nurse.departement)
# class Receptionist(Hospital):
#     department = "Reception"

#     def show_receptionist(self):
#         self.display()
#         print("Dapartment:",Receptionist.department)

# d = Doctor("Cahitra")
# d.show_doctor()
# n = Nurse("Anu")
# n.show_nurse()
# r = Receptionist("Priya")
# r.show_receptionist()

#hybrid Inheritance
# class person:
#     college = "Abc college"

#     def show_person(self):
#         print("College:",person.college)
# class student(person):
#     def show_student(self):
#         print("I am a student")

# class Teacher(person):
#     def show_teacher(self):
#         print("I am a Teacher")

# class Monitor(student):
#     def show_monitor(self):
#         print("I am a Calss Monitor")

# class Teachingassistent(student,Teacher):
#     def show_assistent(self):
#         print("I am a teaching Assistent")

# m = Monitor()
# m.show_person()
# m.show_student()
# m.show_monitor()
# print()
# t = Teachingassistent()
# t.show_person()
# t.show_student()
# t.show_teacher()
# t.show_assistent()






        

