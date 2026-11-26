'''readings = {"WS01": 45.2, "OT02": 98.5, "VM03": 12.6}
# SAVE: one sensor per line, as  name,value
with open("readings.txt","w")as file:
    for sensor, value in readings.items():
        file.write(f"{sensor},{value}\n")
# LOAD: read each line back into a dictionary
loaded={}
with open("readings.txt","r")as file:
    for line in file:
        sensor,value = line.strip().split(',')
        loaded[sensor]=float(value)
print(loaded)'''

