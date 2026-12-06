with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

def connect(light1,light2,reverse=False):
    if light1 not in neighbors:
        neighbors[light1] = set()
    neighbors[light1].add(light2)
    if not reverse: connect(light2,light1,True)

neighbors = {}

for line in lines:
    light1 = int(line.split("-")[0])
    connections = [int(n) for n in line.split("-")[1].split(",")]
    for light2 in connections:
        connect(light1,light2)

INFINITY = max(neighbors.keys())+1

corners = [light[0] for light in neighbors.items() if len(light[1])==2]

scores = dict.fromkeys(neighbors.keys(),INFINITY)
subscores = []

def setScore(scores,light,score):
    scores[light] = score
    for neighbor in neighbors[light]:
        if scores[neighbor]>score+1:
            setScore(scores,neighbor,score+1)

first = True
for corner in corners:
    subscore = dict.fromkeys(neighbors.keys(),INFINITY)
    setScore(scores,corner,0)
    setScore(subscore,corner,0)
    subscores.append(subscore)
    if first and scores[corners[1]]==max([scores[c] for c in corners]): corners[1],corners[2] = corners[2], corners[1]
    if first and scores[corners[3]]==max([scores[c] for c in corners]): corners[3],corners[2] = corners[2], corners[3]
    first = False

center = max(scores.items(), key=lambda s: s[1])[0]
print("Part 1:",center)

WIDTH = subscores[0][corners[1]]
HEIGHT = subscores[0][corners[3]]

coords = []

for light in (1,2,3,2026):
    distances = [s[light] for s in subscores]
    x = (distances[0]-distances[1]+WIDTH)//2
    y = (distances[0]-distances[3]+HEIGHT)//2
    coords.append((x,y))

print("Part 2:",f"{x+20},{66-y}")

# 1 - 17 - (47, 30)
# 2 - 16 - (29, 59)
# d - ?? - (-18,29)

# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.