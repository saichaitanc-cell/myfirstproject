'''low, high, avg = stats([12.6, 10.9, 15.2, 11.2, 13.1])
print(f"Min: {low}, Max: {high}, Avg: {avg:.2f}")'''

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

low, high, avg = stats([12.6, 10.9, 15.2, 11.2, 13.1])
print(f"Min: {low}, Max: {high}, Avg: {avg:.2f}")
print(stats([]))   