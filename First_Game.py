import random
ask=int(input("Press 1 to start the Game: "))
while ask==1:
    print("Welcome to the Rock Paper Scissors World!!!")
    mode = int(input("Press 1 to play with bot and 2 to play multiplayer: "))
    if mode == 1 :
        list = ["R","P","S"]
        cc = random.choice(list)
        uc = input("Enter your choice: ")
        print("Computer choice is:", cc)
        if uc == "R" and cc == "R" or uc == "P" and cc == "P" or uc == "S" and cc == "S" :
             print("Draw")
        elif uc == "R" and cc == "S" or uc == "P" and cc == "R" or uc == "S" and cc == "P" :
             print("You win👌👌👌")
        else:
             print("You lose😒😒😒")
    else:
        list = ["R","P","S"]
        cc = input("Second Player Turn:")
        uc = input("First Player Turn:")
        if uc == "R" and cc == "R" or uc == "P" and cc == "P" or uc == "S" and cc == "S" :
            print("Draw")
        elif uc == "R" and cc == "S" or uc == "P" and cc == "R" or uc == "S" and cc == "P" :
            print("1st player win!")
        else:
            print("2nd player win!")
    ask=int(input("Press 1 to play again or 2 to exit: "))