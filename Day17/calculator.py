def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        raise ZeroDivisionError("cannot divide by Zero")
    return a/b
while True:
    choice = input("Choose (+ - * / or q to quit): ")
    if choice == "q":
        print("Goodbye!")
        break
    try:
        first_num = float(input("Enter first_num: "))
        second_num = float(input("Enter second_num: "))
    
        if choice not in ("+","-","*","/"):
            print("Invalid Choice")
            continue
        if choice == "+":
            result = add(first_num,second_num)
        elif choice == "-":
            result = subtract(first_num,second_num)
        elif choice == "*":
            result = multiply(first_num,second_num)
        else:
            result = divide(first_num,second_num)
    
        print(f"Result: {result}")
    except ValueError:
        print("Enter valid Nums only.")
    except ZeroDivisionError as error:
        print(error)
