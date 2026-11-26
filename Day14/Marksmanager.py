def find_topper(marks):
    if len(marks)==0:
        return None,None
    name, score =max(marks.items(), key=lambda pair:pair[1])
    return name, score

def class_average(marks):
    return sum(marks.values())/len(marks)

def failed_students(marks):
    return [name for name,mark in marks.items() if mark<35]

marks = {"Ravi": 78,"Priya": 92,"Kiran": 34,"Anil": 65,"Sneha": 28,"Arjun": 88}
#marks = {}
if len(marks) == 0:
    print("No students")
else:
    name,score=find_topper(marks)
    avg = class_average(marks)
    fail = failed_students(marks)
    print(f"Topper: {name} ({score})")
    print(f"Class average: {avg:.2f}")
    print(f"Failed (below 35):{', '.join(fail)}")
    print(f"Passed: {len(marks)-len(fail)} of {len(marks)}")