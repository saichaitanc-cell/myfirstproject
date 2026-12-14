'''
Readings: 5
Highest: 121.6 C at 10:03
Lowest: 85.5 C at 10:00
Average: 100.46 C
Overheat (above 120): 10:03'''
import csv
readings = []
with open("temps.csv","r")as file:
    reader = csv.DictReader(file)
    for row in reader:
      time = row["time"]
      temp = float(row["temp"])
      readings.append((time,temp))

print(f"Readings: {len(readings)}")
hightime,hightemp = max(readings,key=lambda pair: pair[1])
print(f"Highest: {hightemp} C at {hightime}")
lowtime,lowtemp = min(readings,key=lambda pair: pair[1])
print(f"Lowest: {lowtemp} C at {lowtime}")
temps = [temp for time,temp in readings]
print(f"Average: {sum(temps)/len(temps)} C")
hot = [time for time,temp in readings if temp>120]
if len(hot) == 0:
    print(f"Overheat (above 120): {"None"} ")
else:
    print(f"Overheat (above 120): {','.join(hot)}")
