import random
word_list = ["apple", "mango", "grape", "peach", "lemon"]
print("Welcome to Hangman Game!")
print("""Rules:      
 - You Have To Guess The Word Letter By Letter(Predict The word By The Number Of Dashes Present)
 - You Have 6 Wrong Attempts Only
 Good Luck!""")
print("Clue: Fruit Name")
secret_word = random.choice(word_list)
guessed_word = ["_"] * len(secret_word)
max_attempts = 6
wrong_guesses = 0
guessed_letters = []
while wrong_guesses < max_attempts and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    # print("Guessed letters:", " ".join(guessed_letters))
    guess = input("Guess a letter: ").lower()
    if guess==guessed_letters:
        print("You have Guessed it Already")
        continue

   
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You've already guessed that letter.")
        continue

    guessed_letters.append(guess)

    
    if guess in secret_word:
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed_word[i] = guess
        print("Good guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess! Attempts left:", max_attempts - wrong_guesses)

if "_" not in guessed_word:
    print("\nCongratulations! You guessed the word:", secret_word)
else:
    print("""\nGame Over! 
               You lose:(
               The word was:""", secret_word)