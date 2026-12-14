'''
import csv
with open("temps.csv","r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        temp = float(row["temp"])
        print(f"{row["time"]}:{temp} C")
     #print(row)
-----------------------------------------     
readings = [
    ["10:00", "VM03", 12.6],
    ["10:01", "VM03", 10.9],
    ["10:02", "VM03", 13.1],
]

with open("voltage.csv","w")as file:
    writer = csv.writer(file)
    writer.writerow(["time","sensor","volt"])#write header row
    for row in readings:
        writer.writerow(row)#write values row
#-------------------------------------------------------
'''
import json
contacts = {"Ravi": "9876543210", "Priya": "9123456780"}
#SAVE FILE
with open("contacts.json","w")as file:
    json.dump(contacts,file,indent=1)
#load Contacts
with open("contacts.json","r")as file:
    loaded = json.load(file)

print(loaded)  # {'Ravi': '9876543210', 'Priya': '9123456780'}