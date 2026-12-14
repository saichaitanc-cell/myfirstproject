def check_temp(t):
    if t > 120:
        return "OVERHEAT"
    elif t> 100:
        return "WARNING"
    else:
        return "OK"

def check_voltage(v):
    if v < 11.5:
        return "LOW"
    elif v > 14.8:
        return "OVER"
    else:
        return "OK"

def to_fahrenheit(c):
    return c * 9/5 + 32

def stats(values):
    if len(values)==0:
        return None,None,None
     
    low=high=total=values[0]
    for value in values[1:]:
        if value < low:
            low = value
        if value > high:
            high = value 
        total = total + value
    avg = total / len(values)
    return low, high, avg
