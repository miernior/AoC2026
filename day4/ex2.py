file = open("input.txt","r")
map = {}
file = file.read().strip()
map = file.splitlines()
string = ""
for i in range(0, len(map)):
    for word in range(0,len(map[i])):
        string = string + map[i][word]
print(string)
score = 0

for p in range(1, len(string) +1):
         x = True
         pattern = ["?"] * p
         for i in range(len(string)):
            if string[i] == "?":
                continue
            pos = i % p
            if pattern[pos] == "?":
                pattern[pos] = string[i]
            elif pattern[pos] != string[i]:
                x = False
                break
         if x == True:
            score += p
            break
print(score)

            
              