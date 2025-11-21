help = """
start - to start the car
stop - to stop the car
quit - to quit the game
"""
Start = False
command = ""
engine = True

while engine:
    command = input("> ").lower()
    if command == "start" and not Start:
        print("Car started...Ready to go!")
        Start = True
    elif command =="start" and Start:
        print("Car already started!")
    elif command =="help":
        print(help)
    elif command =="stop" and Start:
        print("Car stopped.")
        Start = False
    elif command =="stop" and not Start:
        print("Car already stopped.")
    elif command =="quit":
        while True:
            reply = input("are u sure? ").lower()
            if reply == "no":
                break
            elif reply == "yes":
                engine = False
                break
            else:
                print("Only say yes or no please.")
    else:
        print("I did not understand that")
        print("You can type in 'help' if u need any.")
      