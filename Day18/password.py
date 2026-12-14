import string
import random
def make_password(length):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))
     

print("Generated password:", make_password(12))
