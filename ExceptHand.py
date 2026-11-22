#Normal termination
# print(100)
# print(200)
# print(300)
# print(400)
# print(500)

#Forced Termination
# print(100)
# print(200)
# exit()
# print(300)
# print(400)
# print(500)

#Abrupt Termination
# print(100)
# print(200)
# print(300)
# print(400
# print(500)

#compile time Error
# print("Hello"

# def display():
# print("Hello")
# display()

# a = 10
# b = 0
# print(a/b)

# print(x)

# d = {"a":10}
# k = eval(input("enter the key:"))
# print(d[k])

# print(10+"20")

# l = [10,20,30]
# print(l[5])

# x = 10
# x.append(5)

# f = open("data.txt")
# print(1+2+3/3)

# # print((1+2+3)/3)

# n = 10
# if n%2 == 1:
#     print("even number")
# else:
#     print("odd number")

    
# n = 10
# if n%2 == 0:
#     print("even number")
# else:
#     print("odd number")

#Built-in Exceptions
#1.Normal way to handling the exception
# try:
#     n= int(input("Enter the number:"))
# except:
#     print("Invalid input")
# else:
#     print("You entered:",n)

#2.Handling the specific excetion
# print("Execution started")
# try:
#     num = int(input("Enter the integer:"))
# except ValueError:
#     print("Invalid input!please enter an integer value")
# else:
#     print("You entered ",num)
# finally:
#     print("Program execution completed")

# 3.providing alias name for execution
# try:
#     num = 10
#     num.append(5)
# except AttributeError as e:
#     print("Attribute Error occured")
# else:
#     print("No error occured")

# #4.Handling multiple execution using multiple except blocks
# try:
#    num1 = int(input("Enter first number:"))
#    num2 = int(input("Enter second number:"))
#    res = num1/num2
# except ValueError as ve:
#     print("valueError :",ve)
# except  ZeroDivisionError as zde:
#     print("zero division error:",zde)
# else:
#     print("Result:",res)
# finally:
#     print("program execution completed")


#5.Handling multiple execution in a single line
# print("Excecution started")
# try:
#     list = [10,20,30]
#     index = int(input("Enter index value:"))
#     res = list[index]
# except (IndexError,ValueError) as e:
#     print(e)
# else:
#     print(res)
# finally:
#     print("program execution completed")

#6.Handling execution using the exeception class
# print("Execution started")
# d = {1:2,"name":"pyspider",3.5:"orange"}
# try:
#     key = eval(input("Enter the key:"))
#     res = d[key]
# except Exception as e:
#     print(e)
# else:
#     print("key found sucessfully and its value is:",res)
# finally:
#     print("Execution completed")

#7. using raise keyword and handling the error
# print("Execution started")
# try:
#     age = float(input("Enter the age:"))
#     if age<0:
#         raise ValueError("Age cannot be negative")
# except ValueError as e:
#     print("Error:",e)
# else:
#     print("valid age entered",age)
# finally:
#     print("program execution completed")

#8.using nested try and except block
# try:
#     x = int(input("Enter numerator:"))
#     y = int(input("Enter denominator:"))
#     try:
#         res = x/y
#     except ZeroDivisionError:
#         print("Inner block:cannot divide by zero ")
#     else:
#         print("Result:",res)
# except ValueError:
#         print("Outer block:Invalid input,please enter integer")

#custom Exception
# class NegativeAgeError(Exception):
#     pass
# class InvalidAgeError(Exception):
#     pass
# def check_age(age):
#     if age<0:
#         raise NegativeAgeError("Ages cannot be negative value")
#     elif age >= 200:
#         raise InvalidAgeError("Age given is more than 200")
# try:
#     user_age = int(input("Enter the age:"))
#     check_age(user_age)
# except (ValueError,NegativeAgeError,InvalidAgeError) as e:
#     print(e)
# else:
#     print("valid age")

# class InsufficientBalanceError(Exception):
#     pass
# def withdraw(balance,amount):
#     if amount > balance :
#         raise InsufficientBalanceError("Insufficient Balance")
#     else:
#         balance = balance - amount
#         print("withdraw sucessfull")
#         print("Remaining balance is:",balance)
# try:
#         balance = 5000
#         amount = int(input("Enter the withdrawl amount:"))
#         withdraw(balance,amount)
# except InsufficientBalanceError as e:
#         print(e)


#custom exceptio using a class
# class InvalidNameError(Exception):
#     pass
# class check_name:
#     def __init__(self,name):
#         self.name = name
#     def validate_name(self):
#         for i in self.name:
#             if not("A" <=i <= "Z") or ("a" <=i <= "z"):
#                 raise InvalidNameError("Name should contain only alphabets")
# user_name = input("Enter the name:")
# try:
#     obj = check_name(user_name)
#     obj.validate_name()
# except InvalidNameError as e:
#     print(e)
# else:
#     print("Valid name:",obj.name)


# class NameIcorrectError(Exception):
#     pass
# class validate_name:
#     def __init__(self,name):
#         self.name = name
#     def check_name(self):
#         if not(self.name.isalpha()):
#             raise NameIcorrectError("Name should only contain alphabets")
# user_name = input("Enter the name:")
# obj = validate_name(user_name)
# try:
#     obj.check_name()
# except NameIcorrectError as e:
#     print(e)
# else:
#     print("Valid name")

#custom Exception using custom attributes
class WeakPasswordError(Exception):
    def __init__(self,pw,msg):
        self.pw = pw
        self.msg = msg
    def validate_pw(self):
        if len(self.pw)!=8:
            raise self
user_pw = input("Enter the pw:")
object = WeakPasswordError(user_pw,"pw shd be exactly 8 characters")
try:
    object.validate_pw()
except WeakPasswordError as e:
    print(f"{e.pw}:{e.msg}")
else:
        print("Strong password")

class WeakPasswordError(Exception):
    def __init__(self,pw,msg):
        self.pw = pw
        self.msg = msg
user_pw = input("Enter the pw:")
try:
    if len(user_pw)!=8:
        raise WeakPasswordError(user_pw,"should have exactly 8 chars")
except WeakPasswordError as e:
    print(f"{e.pw}:{e.msg}")
else:
    print("strong password")


