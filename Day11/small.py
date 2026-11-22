def to_celsius(f):
    return (f-32)*5/9

def is_even(n):
    return n%2==0


def initials(name):
    result = ""
    for word in name.split():
        result += word[0].upper()+ "."
    return result[:-1]

print(to_celsius(212))
print(is_even(4))
print(is_even(7))
print(initials("Sai Chaitanya Chandragiri"))

