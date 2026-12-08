from math import sqrt

with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

seed = lines[0][6:]
start = int(lines[1][16:])
length = int(lines[2][17:])

def getLetter(seed,pos):
    if pos<len(seed):
        return seed[pos-1]
    step = round(sqrt(2*(pos-len(seed))))
    stepStart = (step*(step-1))//2+len(seed)
    stepIdx = pos-stepStart
    source = step*2-stepIdx
    return getLetter(seed,source)

def getPassword(seed,start,length):
    return "".join(getLetter(seed,i) for i in range(start,start+length))

print("Part 1:",getPassword(seed,start,length))
print("Part 2:",getPassword(seed,100000000000000+start,length))