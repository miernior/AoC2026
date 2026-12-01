map = {}

file = open("input.txt","r")
for line in file:
    line = line.strip()
    line= int(line)
    if line not in map:
        map[line] = 1
    else:
        map[line] += 1




sortedlist = sorted(map.items(), key=lambda x: x[1])
sortedlist.reverse()

print(sortedlist)
score = sortedlist[0][0] * sortedlist[1][0] * sortedlist[2][0]
print("score is",score)
