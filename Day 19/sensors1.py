class Sensor:
    def __init__(self, name, value, unit, high ,low):
        self.name = name
        self.value = value
        self.unit = unit
        self.high = high
        self.low = low
    
    def is_ok(self):
        return self.low <= self.value <= self.high

    def status(self):
        if self.value > self.high:
            return "HIGH"
        elif self.value < self.low:
            return "LOW"
        return "OK"
    def show(self):
        print(f"{self.name}:{self.value} {self.unit} -> {self.status()}")

battery = Sensor("VM03", 10.9,"V",11.5,14.8)
oil = Sensor("OT02",98.5,"C",0,120)
 
battery.show()
oil.show()
print(battery.is_ok())

sensors = [Sensor("VM03", 10.9, "V", 11.5, 14.8),
           Sensor("OT02", 98.5, "C", 0, 120),
           Sensor("WS01", 45.2, "km/h", 0, 250),]

for s in sensors:
    s.show()

faulty = [s for s in sensors if not s.is_ok()]
print(f"Faulty: {', '.join([s.name for s in faulty])}") 