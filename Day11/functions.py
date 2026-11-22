
"""
def greet():
    print("Hello")

greet()
greet()
#--------------------------
def greet(name):
    print(f"Hello {name}!")#Use print only when the job is "show this to the user".

greet("Sai")
greet("Chaitanya")
#--------------------------
def tomiles(km):
    return km*0.625 #use return when the result will be used by other code.

distance = tomiles(25)
print(distance)
print(tomiles(10)+5)

def check_temp(temp,limit=120):  #limit is 120 unless you say otherwise
    if temp > limit:
        print("OVERHEAT")
print("OK")

check_temp(125)
check_temp(125,130)
"""
def check_voltage(voltage):
    if not (0 <= voltage <= 30):
        return "INVALID"
    elif voltage < 11.5:
        return "LOW_VOLTAGE"
    elif voltage > 14.8:
        return "OVER VOLTAGE"
    else:
        return "OK"

for v in [12.6, 10.9, 15.2, 35]:
    status = check_voltage(v)
    print(f"{v} V: {status}")