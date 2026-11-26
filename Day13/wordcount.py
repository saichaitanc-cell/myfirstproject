#the: 6
#voltage: 2
#ecu: 2
counts = {}
paragraph = "the sensor reads the voltage and the ecu checks the voltage then the ecu logs the fault"
words = paragraph.split()
for word in words:
    counts[word] = counts.get(word,0)+1
top3=sorted(counts.items(),key=lambda pair:pair[1],reverse=True)[:3]

for word,num in top3:
    print(f"{word}:{num}")
print(counts)
        