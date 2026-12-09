with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

WIDTH = len(lines[0])
HEIGHT = len(lines)

letters = ".|-F7LJ"

walls = set()
connections = {key: set() for key in ((x, y) for x in range(WIDTH) for y in range(HEIGHT))}
openings = {key: set() for key in ((x, y) for x in range(WIDTH) for y in range(HEIGHT))}

def addConnection(node,connection):
    connections[node].add(connection)
    connections[connection].add(node)
    openings[node].discard(connection)
    openings[connection].discard(node)
    for cx,cy in (node,connection):
        if len(connections[(cx,cy)])!=2: continue
        for dx,dy in ((cx-1,cy),(cx+1,cy),(cx,cy-1),(cx,cy+1)):
            if (dx,dy) in openings: openings[(dx,dy)].discard((cx,cy))

for y, row in enumerate(lines):
    for x, c in enumerate(row):
        if c=="#":
            walls.add((x,y))
            continue
        for nx,ny in ((x,y-1),(x,y+1),(x-1,y),(x+1,y)):
            if nx>=WIDTH or nx<0 or ny>=HEIGHT or ny<0: continue
            if lines[ny][nx]==".": openings[(x,y)].add((nx,ny))
            
for y, row in enumerate(lines):
    for x, c in enumerate(row):
        if c=="|":
            addConnection((x,y),(x,y-1))
            addConnection((x,y),(x,y+1))
        if c=="-":
            addConnection((x,y),(x-1,y))
            addConnection((x,y),(x+1,y))
        if c=="F":
            addConnection((x,y),(x,y+1))
            addConnection((x,y),(x+1,y))
        if c=="7":
            addConnection((x,y),(x,y+1))
            addConnection((x,y),(x-1,y))
        if c=="L":
            addConnection((x,y),(x,y-1))
            addConnection((x,y),(x+1,y))
        if c=="J":
            addConnection((x,y),(x,y-1))
            addConnection((x,y),(x-1,y))

def getShape(node):
    x,y = node
    bottom = (x,y+1) in connections[node]
    top = (x,y-1) in connections[node]
    right = (x+1,y) in connections[node]
    left = (x-1,y) in connections[node]
    if top and bottom: return 1
    if right and left: return 2
    if bottom and right: return 3
    if bottom and left: return 4
    if top and right: return 5
    if top and left: return 6
    return 0

def drawGrid():
    for y, row in enumerate(lines):
        for x, c in enumerate(row):
            letter = letters[getShape((x,y))]
            if c=="#": letter="#"
            print(letter,end="")
        print()

changed = True
while changed:
    #drawGrid()
    #print()
    changed = False
    for node in connections.keys():
        if node in walls: continue
        if len(connections[node])<2 and 2-len(connections[node])==len(openings[node]):
            changed = True
            for opening in openings[node].copy():
                addConnection(node,opening)

drawGrid()

costs = [0,2,3,5,7,11,13]

total = 0
for y, row in enumerate(lines):
    for x, c in enumerate(row):
        baseCost = costs[getShape((x,y))]
        cost = baseCost * ((y+1)+x*1000)
        total += cost

print("Part 1:",total)