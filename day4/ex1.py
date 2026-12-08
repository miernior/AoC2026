file = open("input.txt","r")
map = {}
file = file.read().strip()
map = file.splitlines()
score = 0
for line in range(len(map)):
    barcode = map[line]
    for p in range(1, len(barcode) +1):
         x = True
         pattern = ["?"] * p
         for i in range(len(barcode)):
            if barcode[i] == "?":
                continue
            pos = i % p
            if pattern[pos] == "?":
                pattern[pos] = barcode[i]
            elif pattern[pos] != barcode[i]:
                x = False
                break
         if x == True:
            score += p
            break
print(score)

            
              