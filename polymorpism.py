#method overriding
class animal:
    def speak(self):
        print("Animal makes a sound")
class dog(animal):
    def speak(self):
        print("Dog Barks")

obj = dog()
obj.speak()

class payment:
    def pay(Self):
        print("processing payment")
class UPI(payment):
    print("payment completed using upi")
obj = UPI()
obj.pay()

class vehicle:
    def start(self):
        print("vehicle is satrting")
class Bike(vehicle):
    def start(self):
        print("Bike starts with a self-start button")
obj = Bike()
obj.start()

