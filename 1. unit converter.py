while True:
    weight = int(input("Weight: "))
    unit = input("(L)bs or (K)gs: ")
    if unit.lower() == "k":
        new_weight = weight * 2.2
        print(f"You are {new_weight} pounds.")
    elif unit.lower() == "l":
        new_weight = weight / 2.2
        print(f"You are {new_weight} kilos.")
    elif weight == "quit":
        print("quitting...hope ur satisfied with ur care:)")
        break
    else:
        print("""Only write 
              K for kilos or 
              L for pounds or 
              quit to quit please""")