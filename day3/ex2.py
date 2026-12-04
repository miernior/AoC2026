from pickletools import read_uint4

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


for r in range(height):
    for c in range(width):
        if map[r][c] == "#":
            for down in range(1, height-r):
                for right in range(1, width-c):
                    if map[r+down][c+right] == "#":
                        r3 = r+ down + right
                        c3 = c+ right - down
                        r4 = r + right
                        c4 =  c - down
                        if r3 < height and c4 >= 0:
                            if map[r3][c3] == "#" and map[r4][c4] == "#":
                                score += 1

print(score)
