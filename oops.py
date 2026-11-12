# class example:
#    a= 100 #clss Variable
#    #To define instance var we need consructor in python
#    #__init__()acts as constructor in python
#    def __init__(self,p):
#       self.p=p
#    def meth(self):   # user def instance meth
#       print('I am math')
     

# obj = example(1)#obj
# #Aceesing clss var using clss name and onj name
# print(example.a)
# print(obj.a)
# #accesing instance var using clss name and obj name 
# print(example.p)#AttributeError: type object 'example' has no attribute 'p'
# print(obj.p)
# #accesing instance method using clss name and obj name
# obj.meth()
# example.meth(obj)

#bean class using getter setter methods (traditional approach)
# class CMS:
#    def __init__(self,password):
#       self.__password = password
#       #getting method
#    def get_pw(self):
#       return self.__password
#       #setter method
#    def set_pw(self,new_password):
#       if len( new_password)  == 8:
#          self.__password = new_password
#       else:
#          print("suggesting to keep exactly 8 chars password")
# obj1 = CMS("Lion")
# print(obj1.get_pw())
# obj1.set_pw("king@123")
# print(obj1.get_pw())

#bean class using getter setter methods (pythonic approach)
# class CMS:
#    def __init__(self,password):
#       self.__password = password
#       #getting method
#    def get_pw(self):
#       return self.__password
#       #setter method
#    def set_pw(self,new_password):
#       if len( new_password)  == 8:
#          self.__password = new_password
#       else:
#          print("suggesting to keep exactly 8 chars password")
#    var = property(get_pw,set_pw)

# obj1 = CMS("Lion")
# print(obj1.var)
# obj1.var = "King@123"
# print(obj1.var)


#bean class using getter setter methods (pythonic approach)
class CMS:
   def __init__(self,password):
      self.__password = password
   @property #getting method
   def pw(self):
      return self.__password
   @pw.setter#setter method
   def pw(self,new_password):
      if len( new_password)  == 8:
         self.__password = new_password
      else:
         print("suggesting to keep exactly 8 chars password")

obj1 = CMS("Lion")
print(obj1.pw)
obj1.pw = "King@123"
print(obj1.pw)
