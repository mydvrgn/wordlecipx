from words import get_random_word

NUM_ATTEMPTS = 6
print("Welcome to Wordle!")
def main():
    str = get_random_word()
    word = list(str.lower())
    for z in range(NUM_ATTEMPTS):
        guess = list(input("Enter your guess: ").lower())
        while len(guess) != 5:
            print("Please enter a 5-letter word.")
            guess = list(input("Enter your guess: ").lower())
        result = []
        ind = 0
        remaining_letters = word.copy()
        for i in word:
            if guess[ind] == i:
                result.append(f"[{guess[ind]}]")
                remaining_letters.remove(word[ind])
                ind += 1
            else:
                result.append("B")
                ind += 1
        for j in result:
            if j == "B":
                if guess[result.index(j)] in remaining_letters:
                    result[result.index(j)] = f"({guess[result.index(j)]})"
                else:
                    result[result.index(j)] = f"{guess[result.index(j)]}"
            else:
                pass
        sresult = ' '.join(result)
        print(f"Result: {sresult}")
        if guess == word:
            print(f"Congratulations! You guessed the word in {z+1} tries!") 
            break
        elif guess != word and z == 5:
            print(f"Better luck next time! The correct word was '{str}'.")
            break
if __name__ == "__main__":
    main()
