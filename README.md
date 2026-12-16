Hangman is a word game in which the computer will randomly select a word from the dictionary and the player has to guess it correctly in a given number of turns. 
The word to be guessed is represented by the row of stars. If the guessed letter is present in a word, the script will automatically be placed in the correct places.

Rules to guess the word:

Input single letter in one turn.
Don't use repeated letters.
Turns will be decremented after every guess.
 
*Introduction:
Hangman is a word-guessing game developed using Python. In this game, the computer selects a secret word, and the player attempts to guess it one letter at a time. The player has a limited number of incorrect attempts. The objective is to guess the complete word before all attempts are exhausted.

This project demonstrates the use of Python programming concepts such as loops, conditional statements, strings, lists, functions, and random module operations.
  
*Objectives:
- To develop an interactive word-guessing game.
- To understand the use of Python loops and conditions.
- To implement random word selection.
- To improve logical thinking and problem-solving skills.
- To handle user input and validate guesses.

*Technologies Used:
- Programming Language: Python
- Module: Random
- Platform: VS Code / PyCharm
- Interface: Command Line

*Working Principle:
1. The computer selects a random word from a predefined list.
2. The word is displayed as hidden underscores.
3. The player enters one letter.
4. If the letter is correct, it appears in the correct position.
5. If the letter is incorrect, the number of remaining attempts decreases.
6. The game continues until the player guesses the word or runs out of attempts.
