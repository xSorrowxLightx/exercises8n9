# EXERCISE 1
file = open("practicefile1.txt")

def head(file):
    listedfile = []
    for line in file:
        listedfile.append(line)
    print(listedfile[0])

# head(file)

file.close()

# EXERCISE 2
import time

def wordle(guess):
    print("Processing...")
    time.sleep(1)
    target = "SCOUT"        #target word

    correct_spot = []       #correct letter and spot log
    wrong_spot = []         #correct letter wrong spot log
    unmatched_target = []   #every letter in target that didnt match in the initial check
    unmatched_guess = []    #every letter in guess that didnt match in the initial check

    if len(guess) != 5:     #if the input is not 5 letters
        print("Please enter a 5 character word.")

    elif guess.upper() == target:     #if the upper case version of the input is equal to target
        print("Congrats! You guessed the word!")

    else:
        for g_char, t_char in zip(guess.upper(), target):   #for pair of letters in guess and target
            if g_char == t_char:        #if they are the same
                correct_spot.append(g_char)     #append the correct letter to the log
            else:       #if they arent the same
                unmatched_target.append(t_char) #add the letter to the unmatched target list
                unmatched_guess.append(g_char)  #add the letter to the unmatched guess list

        for g_char in unmatched_guess:      #for every unmatched character in the list
            if g_char in unmatched_target:      #if its present in the unmatched target list
                wrong_spot.append(g_char)       #add it to the log
                unmatched_target.remove(g_char)     #remove the letter to not match it twice

        total_corrects = len(correct_spot) + len(wrong_spot)

        print(f'Your input was: {guess.upper()}')
        #STOP
        #GRAMMAR TIME
        if total_corrects > 1 or total_corrects == 0:
            print(f'Your guess had {total_corrects} correct letters.')
        elif total_corrects == 1:
            print(f'Your guess had {total_corrects} correct letter.')

        if len(correct_spot) == 0:
            print(f'{wrong_spot} are in the wrong spot(s), and {len(correct_spot)} were correct.')
        if len(correct_spot) == 1:
             if len(wrong_spot) == 0:
                print(f'0 are in the wrong spot, and {correct_spot} is correct.')
             if len(wrong_spot) == 1:
                print(f'{wrong_spot} is in the wrong spot, but {correct_spot} is correct.')
             if len(wrong_spot) > 1:
                print(f'{wrong_spot} are in the wrong spot(s), but {correct_spot} are correct.')
        if len(correct_spot) > 1:
            if len(wrong_spot) == 0:
                print(f'0 are in the wrong spot, and {correct_spot} are correct.')
            if len(wrong_spot) == 1:
                print(f'{wrong_spot} is in the wrong spots, but {correct_spot} are correct.')
            if len(wrong_spot) > 1:
                print(f'{wrong_spot} are in the wrong spots, but {correct_spot} are correct.')

def wordleinput():
    print("Welcome to Sophie's Wordle!")
    guess = input("Enter your guess: ")
    wordle(guess)

wordleinput()
