#Replacing an existing method
# class Student:
#     def study(self):
#         print("student is studing python")
# def new_study(self):
#     print("student is studing java")
# Student.study = new_study
# s = Student()
# s.study()

#adding a new method
# class Student:
#     def study(self):
#         print("studing")
# def play(self):
#     print("playing cricket")
# Student.play = play
# s = Student()
# s.study()
# s.play()

#eg3 : MP an onbject
# class Student:
#     def study(self):
#         print("studing")
# def sleep(self):
#     print("sleeping")

# s = Student()
# s.sleep = sleep
# s.sleep(s)

#Eg4 : proper object MP
# from types import MethodType
# class Student:
#     pass 
# def study(self):
#     print("studing")
# s1 = Student()
# s1.study = MethodType(study,s1)
# s1.study()

#Eg5: Changing a Class variable
# class student:
#     college = "ABC college"
# print(student.college)
# student.college = "XYZ college"
# print(student.college)

#Adding an instance variables at runtime
# class student:
#    def display(self):
#         print(student.college)
# s1 = student()
# s1.name = "Rahul"
# print(s1.name)

#Modifying an existing IV
# class Student:
#     def __init__(self):
#         self.name = "Rahul"
# s1 = Student()
# print(s1.name)
# s1.name = "Anjali"
# print(s1.name)

#Adding a new class method using monkey pacthing
# class student:
#     institute_loc = "Btm"
#     @classmethod
#     def display(cls):
#         print(f"My institute loc is {cls.institute_loc}")
# def new_display(cls):
#     print("I am a newly added class method")
# print(dir(student))
# student.new_display = classmethod(new_display)
# print(dir(student))

#Replacement of classmethod

# class student:
#     institute_loc = "Btm"
#     @classmethod
#     def display(cls):
#         print(f"My institute loc is{cls.institute_loc}")
# student.display()
# student.institute_loc = 'Rajajinagar'
# def new_display(cls):
#     print("I am a newly added class method")
#     print(f"My institute loc is{cls.institute_loc}")

# student.display = classmethod(new_display)
# student.display()

# class calci:
#     @staticmethod
#     def addition(a,b):
#         print(f"sum of {a} and {b} : {a+b}")
#         print(dir(calci))
# calci.addition(3,6)
# def multiplication(a,b,c):
#     print(f"product of {a}, {b} and {c}  is {a*b*c}")
# calci.multiplication = staticmethod(multiplication)
# print(dir(calci))
# calci.multiplication(2,5,6)





