import random

words=['PYTHON','PROGRAM','HANGMAN','DEVELOPER','CODE']
word = random.choice(words)
word = word.upper()
guessed = []
attempts = 6

print("WELCOMME TO HANGMAN GAME !")
print(f"Word has {len(word)} letters.")

while attempts >0 :
    display = ' '.join([ch if ch in guessed else '_' for ch in word])
    print(f"\nword; {display}")
    print(f"Attempts left: {attempts}")
    guess = input("Enter a letter: ").upper()

    if guess in guessed:
        print("you already gussed that letter.")
        continue

    guessed.append(guess)
    if guess not in word:
        attempts -= 1
        print(f"WORONG GUESS!")
    else:
        print(f"GOOD GUESS!")

        if all (ch in guessed for ch in word ):
            print(f"\n Congurations! You guessed the word: {word}")
            break

        if attempts ==0:
            print(f"\n GAME OVER! The word was:{word}")
