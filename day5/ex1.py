
from itertools import product
def add(A,B):
    return int(str(A) + str(B))
def mul(A,B):
    B = int(B[1])
    return(A*B)    

def div(A,B):
    B = int(B[1])
    return int(A/B) 

def octal(A):
    A = oct(A)
    return int(A[2:len(A)])

def bksp(A):
    if len(str(A)) == 1:
        return 0
    else:
        A = str(A)
        A = A[0:len(A)-1]
        return int(A)

def cross(A,B):
    B1 = B[0]
    B2 = B[3]
    return int(str(A).replace(B1, B2))


file = open("input2.txt","r")
file = file.read().strip()
com = file.split()
commands = {}
x = 0
for words in com:
    string = ""
    for i in range(1, len(words)-1):
        string += words[i]
    commands[x] = string
    x = x +1
symbols = {}
for i in range(0, len(commands)):
    match(len(commands[i])):
        case 1:
            symbols[i] = "C"
        case 3:
            symbols[i] = "O"
        
        case 2:
            if commands[i][0] == "*":
                symbols[i] = "M"
            else:
                symbols[i] = "D"
        case 4:
            if commands[i][0] == "b":
                symbols[i] = "B"
            else:
                symbols[i] = "V"    
        case _:
            print ("error")



reachable = {0}

numbers = "012345678"

for i in range(1,4):
    for combination in product(numbers, repeat=i):
        current_score = 0

        for x in combination:
            x = int(x)

            match symbols[x]:
                case "C":
                    current_score = add(current_score, commands[x])
                case "O":
                    current_score = octal(current_score)
                case "D":
                    current_score = div(current_score, commands[x])
                case "M":
                    current_score = mul(current_score, commands[x])
                case "V":
                    current_score = cross(current_score, commands[x])
                case "B":
                    current_score = bksp(current_score)

        reachable.add(current_score)

print(sum(reachable))