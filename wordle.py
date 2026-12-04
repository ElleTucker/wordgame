import random

file = open("words.txt", "r")
wordlist = []
for word in file:
    wordlist.append(word.replace("\n", ""))
answer = wordlist[random.randint(0, len(wordlist) - 1)]
continuedGame = True
while continuedGame:
    line = input("Guess the 5 letter word: \n")
    while len(line) != 5:
        line = input("Error, type a 5 letter word: \n")
    answer = list(answer)
    line = list(line) 
    count = 0
    for letter in range(5):
        if answer[letter] == line[letter]:
            count += 1
    if count == 5:
        continuedGame = False
        print("Correct!")
    else:
        sentence = f"You got {count} letters correct. Try again: \n"
        print(sentence)
