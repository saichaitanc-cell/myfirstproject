import sensor_utils as u

volts = [12.6, 10.9, 15.2, 13.1]
temps = [85.5, 104.8, 121.6]

#Stats for volts
low, high, avg = u.stats(volts)
print(f"Volts -> Min: {low}, Max: {high}, Avg: {avg:.2f}")
#Stats for temps
low, high, avg = u.stats(temps)
print(f"Temps -> Min: {low}, Max: {high}, Avg: {avg:.2f}")
#checking temp and voltage
for t in temps:
  print(f"{t} C: {u.check_temp(t)}")
for v in volts:
  print(f"{v} V: {u.check_voltage(v)}")
