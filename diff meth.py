#Instance Method
# class student:
#     institute_name = "pyspider"
#     institute_loc = "BTM"

#     def __init__(self,name,Gender):
#         self.name = name
#         self.Gender = Gender
#     def display_std_details(self):
#         print(f"Student Name:{self.name}")
#         print(f"Student gender:{self.Gender}")
#         print(f"Institute Name:{student.institute_name}")
#         print(f"Institute loc:{student.institute_loc}")

#     def change_name(self,new_name):
#         self.name = new_name
# # s1 = student("Jhon","Male")
# # s1.display_std_details()
# # s1.change_name("Jhony")
# # s1.display_std_details()

# #class methods
# class students:
#     institute_name = "pyspider"
#     institute_loc = "BTM"

#     @classmethod
#     def institute_details(cls):
#         print(f"Institute Name:{cls.institute_name}")
#         print(f"Institute loc:{cls.institute_loc}")

#     @classmethod
#     def change(cls,new_name,new_loc):
#        cls.institute_name = new_name
#        cls.institute_loc = new_loc
# obj = students()
# obj.institute_details()
# obj.change("Jspider","Rajajinagar")
# print()
# obj.institute_details()

#static method
class Addition:
    @staticmethod
    def add_nums(a,b):
        print(a+b)
obj = Addition()
obj.add_nums(2,3)
Addition.add_nums(23,89)