#  GUESSING GAME 2.0 🎮
## Overview 📜
This program is a better number guessing game where the computer selects a secret number and the player tries to guess that number
## Features 🎇
- The player inputs hes name
- The player is allowed to select a difficulty between easy, medium and hard.
- The player then begins playing by guessing a number
- Based on difficulty , the player has several lives which allow guessing and a score.
- Delpleting the lives means a gameover with the lowest score, while making the right guess with little to no lives lost will have a higher score
- A Replay systme that makes the player make a choice to continue playing or not at the end of the game.

## Tech stack🔨
- Editor used:VS Code
- Python version used: 3.14.3
- Libraries or modules used:Random module used,no libraries used

# Installation📥

### Prerequisites
- Python 3 installed 

### Running the project
1.Download or clone the repository
2.Navigate to the project directory
3.Run the following command

''' bash 
python"main.py"

## Usage 💡
The player is asked to input their name,then comes a list of difficulties that the player has to choose from.Each difficulty has its own set of lives and score,for example the easy difficulty has a low risk , low reward and a low range of numbers while hard has a high risk, high reward and a high range of numbers.

Once the player selects the difficulty,the game starts and propmts you to guess the number.As stated the player has his own set of lives and once the lives are depleted due to incorrect guesses thet game is over.Meanwhile a score system makes sure that each difficulty has its own set of scores, guessing the right number on the first try has the highest score because less or no lives were used as compared to using all of them.

An error message is given if the player prompts input that is not ideal.

Once the game is done (either in a win or a lose),You are able to choose to replay the game or not.


## Development process🔄
 i know ive built a guessing game before but this one is the one that truely challenged me and binds a majority of concepts in python that ive learn.

 As always i start by placing out ideas on my notebook to see how they connect,I began with a basic welcome screen, propmt to the user to guess the correct random number, genarating a random number in a varible with the random module, looping the program and deciding when to stop and when to continue the program.Like that it makes a basic guessing game, then i began complexifying it by adding more functionality in which ill breifly explain all of them(This was what was new in this project that my old one did not have, made it more exiciting):
 - a difficulty selection
 - a replay system(already added)
 - a score system
 - lives and error handling

 For the difficulty selection, i defined several functions that return their specific values for a guess limit, score ,lives and penalty.Then a print message displays the difficulty followed by an input prompt to choose between them, When the player chooses a difficulty, the appropiate function is called which return nessecary variables thatt are used througout the program.

 A replay system in which you have the main program in a loop so that the player can choose if they want to replay or not(a condition validates the loop to keep running or not).
 Two loops are found in the main program, the outer loop validates the difficulty block(and the inner loop), the inner loop validates the players input.

A score system which uses a varible from a selected difficulty,theres a unique score to each diffificulty and a penalty, when the players guessed incorretly , that score reduces by a penalty, the easy difficulty has a low score and a low penelty as well as a low guessing range of numbers and for the hard difficulty it has a high score and a high penalty as well as a high guessing of numbers.

lives also come from difficulty and have different values according to them, if the user guesses incorrectly , a calculation deducts a life from the live.Onces the lives are finished ,a gammeover message is displayed.There are many or less lives accoreding to the difficulty selected.

The program has some initail variables that helps the loop initialize.
Several else statements and the try block handles errors .

## Lesson Learned 🎓
- one global key word can declare many variables in one line using commas ,as well is return,it returns many variables.
- a function does always need a calculation or intermediate variables ,sometimes it can return nothing but variables with the return statement(makes sure that if those variables are to be used by the program,declare them in a global scope)
- take some time off when you struggle with a bug or a problem, sleep abit, get outside see some peers and then everything feels clear when you come back to your desk
- when dealing with loops ,make sure that each loop has its own variable that validates it.
- make sure that when dealing with a try block , put it inside of a loop so that it doesnt accidentally affect the other loop or the overall program (follow a block of codes indentation)
## Areas for imporvement 📈
- Add a score history
- improving score system and the accumalation of points.
- add a high score with its appropraite gamemode

- i know the program looks tedidious and has some imperfections to it but i like how i built this and firgured out every problem even though it took abit of time.Plus its very addictive to play, especaially the hard mode.
