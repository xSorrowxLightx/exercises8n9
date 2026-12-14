#EXERCISE 1

words = open('words.txt').read().split()

def is_anagram(word1, word2):
    word1_sort = sorted(word1)
    word2_sort = sorted(word2)

    if word1_sort == word2_sort:
        return True
    else:
        return False

def anagram_finder(input, words):
    counter = 0
    log = []
    word1_sort = sorted(input)
    for word in words:
        word_sorted = sorted(word)
        if is_anagram(word1_sort, word_sorted) == True:
            counter += 1
            log.append(word)
    return counter, log

print(anagram_finder("mite", words))

#EXERCISE 2

def reverse_word(word):
    return ''.join(reversed(word))

def is_palindrome(input, words):
    if reverse_word(input) in words:
        return True
    else:
        return False

print(is_palindrome("rotator", words))

#EXERCISE 3

def reverse_sentence(input):
    pieces = input.split()
    pieces.reverse()
    yodaspeak = ' '.join(pieces).capitalize()
    return yodaspeak

print(reverse_sentence('This is reverse'))

#EXERCISE 4

def total_length(input):
    stringy = list(input)
    stringletters = "".join(stringy)
    return len(stringletters), len(stringy)

print(total_length(words))
