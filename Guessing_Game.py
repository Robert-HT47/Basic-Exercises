# numbers = []
# for x in range(1, 10):
#     if x / 2 == x//2:
#         numbers.append(x)
#         print(x)
# print(f"We have {len(numbers)} even numbers from 1 through 10")
# def greet(name):
#     return (f"Good morning {name}")


# greets = greet("Robel")
# print(greets)
# capitals = {"USA": "Washington D.C.", "India": "New Delhi",
#             "China": "Beijing", "Russia": "Moscow"}
# for key in capitals.items():
#     print(key)
# print(int("5"))
# print(int("five"))
def guess_game():
    import random

    def reply():
        return (f"{name}, you chose {answer}. \nI was thinking about number {number}")

    def stats():
        return (f"Game count: {game_count} \n{name}'s wins: {win_count} \nYour winning percentage: {win_percentage}%")

    # I didnt use the restart function because the variable "play" was stuck on grey and couldnt work with that.

    def restart():

        try:
            while True:
                question = input(
                    f"Play again, {name}?\n Y for Yes or \nQ to Quit\n> ")
                if question.upper() == "Y":
                    break
                elif question.upper() == "Q":
                    play = False
                    print(f"Thanks for playing {name}")
                    break

                else:
                    print("Only write 'Y' or 'Q'.")
        except ValueError:
            print("Only write 'Y' or 'Q'.")

    game_count = 0
    win_count = 0
    options = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    win_percentage = 0
    name = input("What's your name?: ")
    print(f"Welcome {name}")
    play = True
    # I used play instead of while True because thats the only way I found
    # that worked for the 'Q' for quit task.
    while play:
        number = random.randint(1, 10)
        answer = input(
            f"Guess which number I'm thinking of... 1 through 10.\n> ")
        try:
            if int(answer) == number:
                win_count += 1
                print(reply())
                print("🎉 You win!")
                game_count += 1
                win_percentage = (float(win_count)/float(game_count)) * 100
                print(stats())

                try:
                    while True:
                        question = input(
                            f"Play again, {name}?\n Y for Yes or \nQ to Quit\n> ")
                        if question.upper() == "Y":
                            break
                        elif question.upper() == "Q":
                            play = False
                            print(f"Thanks for playing {name}")
                            break

                        else:
                            print("Only write 'Y' or 'Q'.")
                except ValueError:
                    print("Only write 'Y' or 'Q'.")

            elif int(answer) in options and answer != number:
                print(reply())
                print("😔 You lost. Better luck next time!")
                game_count += 1
                win_percentage = (float(win_count)/float(game_count)) * 100
                print(stats())

                try:
                    while True:
                        question = input(
                            f"Play again, {name}?\n Y for Yes or \nQ to Quit\n> ")
                        if question.upper() == "Y":
                            break
                        elif question.upper() == "Q":
                            play = False
                            print(f"Thanks for playing {name}")
                            break

                        else:
                            print("Only write 'Y' or 'Q'.")
                except ValueError:
                    print("Only write 'Y' or 'Q'.")

            else:
                print("Only write numbers from 1 - 10.")
        except ValueError:
            print("Only write numbers from 1-10. No words allowed.")
    game_count = 0
    win_count = 0
