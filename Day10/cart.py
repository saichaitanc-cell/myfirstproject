cart = {}
while True:
    choice = input("\na-Add  r-Remove  s-Show  q-Quit\nChoose: ")
    if choice == "q":
        print("Goodbye!")
        break
    elif choice == "a":
        while True:
            item =input("Item to add (or 'done' to finish): ").strip()#Even when the user types spaces, .strip() removes them and turns them into ""
            if item.lower() in ("checkout","done"):
                print("Items added in cart")
                break
            if item == "":
                print("Please add item")
                continue
            cart[item]=cart.get(item,0)+1
            print(f"Added:{item}")
    elif choice == "s":
        if len(cart)==0:
            print("Cart is empty")
        else:
            number = 1
            for item,qty in sorted(cart.items()): #.items(): all the key–value pairs, for looping
                if qty>1:
                    print(f"{number}. {item}({qty})")
                else:
                    print(f"{number}.{item}")
                number+=1
    elif choice == "r":
        rem = input("Item to remove: ").strip()
        if rem in cart:
            cart[rem]-=1   #take one away
            if cart[rem] == 0:
               del cart[rem]
            print(f"removed {rem}")
        else:
            print(f"{rem} is not in the list")
    else:
        print("Invalid choice")