file = open("input.txt","r")
program = file.read().strip()
map = {}
map = program.splitlines()
height = len(map)
width = len(map[0])
score = 0
for r in range(height):
    for c in range(width):
        if map[r][c] == "#":
            side = 1
            for x in range(r+1, height):
                if map[x][c] == "#":
                    y = c+side
                    if y < width:
                        if map[x][y] == "#" and map[r][y] == "#":
                            score += 1
                side += 1
print(score)




