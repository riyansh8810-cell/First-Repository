import random
print("Welcome to the Guessing game!")
print("-----------------------------")
print()
print("Details:>> When you will start the game, the computer will pick a number from 1 to 100.") 
print("           Then you will have 10 chances to guess it.")
print("           If you guess correctly before your lives get over you win.")
print("           If you fail to guess even after using 10 lives , Then you Lose")
print()
list = [*range(1,101)]
ask = int(input("Press 1 to start the game or press 2 to exit:> "))
print()
print("Okayy So let's Begin:>>>")
print()
lives = 10
ans = False
cc = random.choice(list)
while ask == 1 and lives > 0 and ans == False:
    uc = int(input(f"Enter your guess :>"))
    if uc > cc:
        print("The number is lower")
        lives -= 1
        print(f"{lives} lives remaining")
    elif uc < cc:
        print("The number is Higher")
        lives -= 1
        print(f"{lives} lives remaining")
    else:
        print("Congractulations your guess is correct!")
        print("You won the Game")
        ans = True
        ask = int(input("Press 1 to play the game again or press 2 to exit:> "))
        if ask == 1:
            ans = False
            lives = 10
            cc = random.choice(list)
        else:
            ans = ans
            lives = lives 
    if lives == 0:
        ask = int(input("Press 1 to play the game again or press 2 to exit:> "))
        if ask == 1:
            ans = False
            lives = 10
            cc = random.choice(list)
        else:
             ans = ans
             lives = lives 


