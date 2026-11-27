import random
import hangman_ascii
import hangman_words

print(hangman_ascii.hangman)


words = hangman_words.words

word = random.choice(words)

word_to_guess = ""

guessed_words = []

for i in word:
    word_to_guess += "_"

lives = 6

while True:

    if lives == 0:
        print(f"\n\n\n\nYou lose all your lives, the word was {word}.")
        break

    print(f"\n\n\n****************************{lives}/6 LIVES LEFT****************************")
    print(f"Word to guess : {word_to_guess}")


    guess = input("Guess a letter for the above word : ")

    if guess in word:
        for index, letter in enumerate(word):
            if letter == guess:
                word_to_guess = word_to_guess[:index] + letter + word_to_guess[index+1:]
        print(f"Nice '{guess}' is in the word.")
        
    else:
        if guess in guessed_words:
            print(f"You have already tried {guess} try another letter.")   
        else: 
            lives -= 1
            print(f"'{guess}' is not in the word. You lose a life")

    guessed_words.append(guess)

    if lives == 6:
        print(hangman_ascii.hangman0)
    elif lives == 5:
        print(hangman_ascii.hangman1)
    elif lives == 4:
        print(hangman_ascii.hangman2)
    elif lives == 3:
        print(hangman_ascii.hangman3)
    elif lives == 2:
        print(hangman_ascii.hangman4)
    elif lives == 1:
        print(hangman_ascii.hangman5)
    elif lives == 0:
        print(hangman_ascii.hangman6)

    if word_to_guess == word:
        print(hangman_ascii.win)
        print(f"\n\n\nGGs you won!. The word was {word}.")
        break


