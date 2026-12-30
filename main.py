#=====================================GUESSING GAME 2==========================================="

print("==============================================================================================\n"
      "GUESSING GAME\n " 
      "==============================================================================================")

import random as rd

# Functions that define difficulty

def easy():
    global guess_limit, lives, score, penalty
    lives = 7
    guess_limit = 20
    score , penalty = 20, 2
    return guess_limit, lives, score, penalty

def medium():
    global guess_limit, lives, score, penalty
    guess_limit = 50
    lives = 6
    score, penalty = 40, 5 
    return guess_limit, lives , score , penalty   

def hard():
    global guess_limit, lives, score, penalty
    guess_limit = 100
    lives = 5
    score, penalty = 60, 8
    return guess_limit, lives, score , penalty


# MAIN PROGRAM

player_name = input("Enter your name:")
keep_playing = "YES" # initializer

while keep_playing == "YES":# outer while loop, selects difficulty,one bug, it never reinitializes because the condition is always true
    try: # game logic
        if keep_playing == "YES": 
            print("\n"
                "1.Easy   (7 lives)\n"    
                "2.Medium (6 lives)\n"
                "3.Hard   (5 lives) \n")
            
            difficulty = int(input("Select a difficulty:"))

            if difficulty not in [1, 2, 3]:
                print("Error,thats not a valid difficulty.")
                continue # continue skips the intruction of the current iteration and goes at the beginning of the program
            elif difficulty == 1:
                easy()
            elif difficulty == 2:
                medium()
            elif difficulty == 3:
                hard()

            correct_guess = rd.randint(1, guess_limit) # correct number

            while True: # inner while loop
                    try:
                        if lives == 0:
                            print("GameOver,You ran out of lives.💀☠ \n" # game over message
                                f"The correct number was {correct_guess} \n"
                                f"score = {score}")
                            break

                        else:

                            users_guess = int(input(f"Guess a number from 1-{guess_limit}  :"))

                            if users_guess > guess_limit:
                                print("Error, gone beyond range.")
                            elif users_guess < 1:
                                print("Error, negative numbers arent allowed")
                            else: # Add an exception handles to handle value errors
                                if users_guess == correct_guess:
                                    print("You guessed the correct number.\n"
                                        "Just Right! \n "
                                        f"Score = {score}")
                                    break
                                elif users_guess != correct_guess:
                                    score -= penalty
                                    lives -= 1
                                    print(f"Wrong. You have {lives} lives remaining, Try again") # Make sure to change this to an elif statement
                                    if users_guess > correct_guess: # a sort of hint message
                                        print("Too High! \n")
                                    elif users_guess < correct_guess:
                                        print("Too Low \n ")
                                else:
                                    print("Invalid input")
                                    continue
                    except ValueError:
                        print('Error, Thats not a number')
                        continue   

        keep_playing = input(f"Do you wish to replay the game?(yes or no):").upper() # Replay mechanism
        if keep_playing == "NO":
            print(f"{player_name} ended the game.") # This if block validates the outer loop
            
        elif keep_playing != "YES": 
            print("Invalid input stated")
            continue # This continue statement does not of course continue because of the outer loop condition(basically a bug)
    except ValueError:
        print("Error, thats not a valid selection.") 
        continue
            





            




