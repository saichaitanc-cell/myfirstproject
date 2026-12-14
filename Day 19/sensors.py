class Sensor:
    def __init__(self, name, value, unit): #dunder init method
        self.name = name
        self.value = value
        self.unit = unit
    def show(self):
        print(f"{self.name}: {self.value} {self.unit}")

ws01 = Sensor("WS01", 45.2, "km/h") #build Object1
ot02 = Sensor("OT02", 98.5, "C")    #build Object2

ws01.show() # WS01: 45.2 km/h
ot02.show() # OT02: 98.5 C

print(ot02.value)   # 98.5  read an attribute
ot02.value = 101.3  # change it
ot02.show()         # OT02: 101.3 C


