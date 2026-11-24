#Squares of 1 to 10 → [1, 4, 9, ..., 100]
squares = [n*n for n in range(1,11)]
print(squares)
#Only the even numbers from [3, 8, 11, 14, 20, 7] → [8, 14, 20]
evennum = [value for value in (3,8,11,14,20,7) if value %2 == 0]
print(evennum)
#The length of each word in ["sensor", "ecu", "voltage"] → [6, 3, 7]
wordlength = [len(word) for word in("sensor", "ecu", "voltage")]
print(wordlength)
readings = [12.6, 10.9, 15.2, 11.2, 13.1, 35.0] 
# only the readings that are between 11.5 and 14.8 → [12.6, 13.1]
values = [r for r in readings if 11.5 <=r<=14.8]
print(values)
#python
#sensors = {"WS01": 45.2, "OT02": 98.5, "VM03": 12.6, "LP04": 3.3}
#...Print the sensors sorted by value, largest first:
#...[('OT02', 98.5), ('WS01', 45.2), ('VM03', 12.6), ('LP04', 3.3)]
#...Hint: sorted(...) with key=lambda and reverse=True.
sensors = {"WS01": 45.2, "OT02": 98.5, "VM03": 12.6, "LP04": 3.3}
ranked = sorted(sensors.items(), key = lambda pair:pair[1],reverse = True)
print(f"Smallest is: {ranked}")
