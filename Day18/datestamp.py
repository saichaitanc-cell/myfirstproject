import datetime

now = datetime.datetime.now()
print(now.strftime("%d-%m-%Y"))    #06-12-2026
print(now.strftime("%B %d, %Y"))   #December 06, 2026
print(now.strftime("%A, %I:%M %p")) #Sunday, 07:07 PM