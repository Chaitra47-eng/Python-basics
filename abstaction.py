from abc import ABC, abstractmethod
class Fan(ABC):
    min_speed = 1
    max_speed = 5
    def __init__(self,current_speed,blades):
        self.current_speed = current_speed
        self.blades = blades
    @abstractmethod
    def turn_on(self):
        pass
    def motor(self):
        print("Motor starts rotating")

    @abstractmethod
    def change_speed(self,new_speed):
     pass


