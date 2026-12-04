# Add necessary imports here
import random


def get_five_letter_words() -> list[str]:
    with open('usaWords.txt') as file:
        words = [line.rstrip() for line in file]
    five_letter = []
    for word in words:
        if len(word) == 5:
            five_letter.append(word)
    return five_letter


def calculate_score(answer: str, guess: str) -> str:
    correct_letter = []
    answer_print = []
    for letter in answer:
        correct_letter.append(letter)

    for l in range(len(correct_letter)):
        if correct_letter[l] == guess[l]:
            answer_print.append('G')
        elif guess[l] in correct_letter:
            answer_print.append('Y')
        else:
            answer_print.append('B')
    answer_print = ''.join(answer_print)
    return answer_print


def main():
    # create a list of all five letter words
    five_letter_list = get_five_letter_words()

    # choose a word from the list to be the answer
    answer = random.choice(five_letter_list)

    # print a welcome message and the rules of Wordle
    print("Welcome to Wordle! You have six chances to guess the five letter Word.")
    print("A letter G means you got that letter correct and in the right position.")
    print("A letter Y means you matched a letter, but it is in the wrong position.")
    print("A letter B means that letter does not appear in the correct word.")

    # Let the player keep guessing until they have guessed 6 times or won
    guess_count = 0
    guess_list = []
    guess_word_list = []
    while guess_count != 6:
        guess = input("What is your guess? ")
        if guess not in five_letter_list:
            print("This guess is not in our dictionary")
            continue

        score = calculate_score(answer, guess)
        guess_list.append(score)
        guess_word_list.append(guess)
        for j in range(len(guess_list)):
            print('Guess ', 1 + j, ' ', guess_word_list[j], guess_list[j])
        guess_count = guess_count + 1
        if guess == answer:
            print("You win. You got it in ", guess_count, "guesses.")
            break
    if guess_count == 6:
        print("You lose, you did not get it in 6 guesses.")


if __name__ == '__main__':
    main()
