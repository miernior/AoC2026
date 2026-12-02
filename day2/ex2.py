file = open("input.txt","r")
string = file.read().strip()
score = 0
program = ""
for color in "rvbgyo":
    program = program + color * string.count(color)
previousScore = 1
text = ("roygbv")
programLen = len(program)
programLetter = 0

i = 1
while True:
    if text[i] == program[programLetter]:
        score = score + previousScore
        previousScore = 1
        if (programLetter == programLen - 1):
            break
        else:
            programLetter = programLetter + 1
    else:
        previousScore = previousScore + 1
    i = i + 1
    if i == len(text):
        i = 0
print(score)
