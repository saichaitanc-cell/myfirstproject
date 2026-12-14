import random
import datetime

#random
print(random.randint(1,2))
print(random.choice(["WS01","OT02","VM03"]))
nums = [1,2,3,4,5]
random.shuffle(nums)
print(nums)
print(round(random.uniform(11.0, 15.0), 2))

now = datetime.datetime.now()
print(now)
print(now.strftime("%d-%m-%Y"))
print(now.strftime("%H-%M-%S"))

    