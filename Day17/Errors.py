'''try:
    number = int(input("Enter a number: "))
    print("This is a number.")
except:
    print("Not a number.")

print("Program Continues")'''
#------------------------------------------
'''try:
    a = float(input("Enter First num: "))
    b = float(input("Enter Second num: "))
    print(a/b)
except ValueError:
    print("Values only!")
except ZeroDivisionError:
    print("no non divisible numbers")''' 
#-------------------------------------------
'''
while True:
    try:
        age = int(input("Enter value: "))
        break
    except ValueError:
        print("enter numbers only.")

print(f"you age next year will be {age+1}")
'''
#-------------------------------------------
'''
def check_voltage(v):
    if v<0 or v>30:
        raise ValueError(f"Invalid voltage:{v} V")
    return "OK" if 11.5<=v<=14.8 else "FAULT"

try:
    print(check_voltage(12.5))
    print(check_voltage(-5))
except ValueError as e:
    print(f"Sensor error:{e}")
'''

try:
    print(10/0)
except:
    print("cannot be divisible.")
finally:
    print("Check complete")
