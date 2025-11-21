from Guessing_Game import guess_game
from Number_operation import operation

name = input("What's your name?..  ")
play = True
while play:
    while True:
        try:
            choice = input(
                f"{name}, Welcome to the Arcade!\nPlease Choose a game:\n1 = Guess My number \n2 = Number Operation\n\nOr type quit to exit the Arcade\n> ")
            if choice.lower() == "quit":
                print("Thanks for playing!")
                play = False
                break
            elif int(choice) == 1:
                guess_game()
                break
            elif int(choice) == 2:
                operation()
                break
            else:
                print(
                    "Only write 1 or 2 to play either game or 'quit' to exit the Arcade")
        except ValueError:
            print("Only write 1 or 2 to play either game or 'quit' to exit the Arcade")
