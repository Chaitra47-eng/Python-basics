# #Aggregation
# class passenger:
#     def __init__(self,p_name,ticket_no,seat_no,gender):
#         self.p_name = p_name
#         self.ticket_no = ticket_no
#         self.seat_no = seat_no
#         self.gender = gender

#     def details_passanger(self):
#         print(f"passanger Name:{self.p_name}")
#         print(f"Ticket No:{self.ticket_no}")
#         print(f"seat No :{self.seat_no}")
#         print(f"Gender:{self.gender}")

# class Bus:
#     def __init__(self,passenger_obj,bus_no,bus_name,source,destination):
#         self.passenger_obj = passenger_obj
#         self.bus_no = bus_no
#         self.bus_name = bus_name
#         self.source = source
#         self.destination  = destination

#     def details_bus(self):
#         print(f"Bus No:{self.bus_no}")
#         print(f"Bus Name:{self.bus_name}")
#         print(f"Source:{self.source}")
#         print(f"Destination:{self.destination}")

# p1 = passenger("king","T-09","S-23","male")

# B= Bus(p1,"KA 09 6789", "Leo","Benglore","Mysore")
# B.details_bus( )
# p1.details_passanger( )

#compostion
class battery:
    def __init__(self,type,capacity):
        self.type = type
        self.capacity = capacity

    def details_battery(self):
        print(f"Battery:{self.type}")
        print(f"capacity:{self.capacity}")
class mobile:
    b1 = battery("lithum-ion","4000mah")

    def __init__(self,brand,os):
        self.brand = brand
        self.os = os
        self.b2 = battery("lithium-ion","5000mah")

    def details_mobile(self):
        print("Brand:{self.brand}")
        print("os:{self.os}")
M = mobile("OPPO","Andriod")
M.details_mobile()
M.b1.details_battery()
M.b2.details_battery()