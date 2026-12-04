with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

points = set()

total = 0
for y in range(len(lines)):
    for x in range(len(lines[0])):
        if lines[y][x]!='#': continue
        points.add((x,y))
        for size in range(1,min(len(lines)-y,len(lines[0])-x)):
            if lines[y][x+size]=='#' and lines[y+size][x]=='#' and lines[y+size][x+size]=='#':
                total+=1

print("Part 1:",total)

count = 0
for point1 in points:
    for point2 in points:
        if point1==point2: continue
        dx = point2[0] - point1[0]
        dy = point2[1] - point1[1]
        point3 = (point2[0]-dy,point2[1]+dx)
        if not point3 in points: continue
        point4 = (point1[0]-dy,point1[1]+dx)
        if not point4 in points: continue
        count+=1

print("Part 2:",int(count/4))