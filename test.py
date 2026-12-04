"""print ("Hello World!")
number = 5
number2 = 5
sentence = "Hello" + str(number)
print (number)
print (sentence)

if number > number2:
    print("YAY")
elif number >= number2:
    print("huhh???")
else:
    print("no..")
print(number << 3)

numlist = [2, 4, 6, "hello", 3.5, sentence]
print(numlist[:3])
numlist[2:4] = [5, 4, 3, 2, "AHHHHHHH"]
print(numlist)
numlist.append("hello")
numlist.insert(2, 0)
print(numlist)
numlist.remove(4)
numlist.pop(6)
print(numlist)

for x in numlist:
    print(x)
for x in range(10):
    print(x)
i = 1
while i <=7:
    print(i)
    i+=1

thisBook = {0:"hi", 1:"hello", 2:"howdy", "3":3, "four":"this is a 4"}
print(thisBook["four"])

date = 0
while date<=8:
    match date:
        case 1:
            print("Monday")
        case 2:
            print("Tuesday")
        case 3:
            print("Wednesday")
        case 4:
            print("Thursday")
        case 5:
            print("Friday")
        case 6:
            print("Saturday")
        case 7:
            print("Sunday")
        case _:
            print("Oops, no match :(")
    date+=1

name = input("What's your name? ")
print(name)

a = input("Ener first number:")
b = input("Enter second number:")
print(int(a) + int (b))
"""

file = open("data.txt", "r")
continueInput = True
dataArray = []
for word in file:
    dataArray.append(word)
print(dataArray)
"""while continueInput == True:
    line = input("Enter data: ")
    if line == "q":
        file.close()
        continueInput = False
    else:
        continueInput = True
        file.write("\n" + line)"""
