from sympy import *

with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
locationNames = list({word for word in " ".join(lines).split(" ") if word and all((c in letters for c in word))})
locations = {loc: i for i, loc in enumerate(locationNames)}

size = len(locationNames)

A = []
Bx = []
By = []

for line in lines:
    words = line.split(" ")
    if 'at' in words:
        location = locations[words[0]]
        row = [0]*size
        row[location] = 1
        A.append(row)
        Bx.append(int(words[3].split(",")[0]))
        By.append(int(words[3].split(",")[1]))
    if 'from' in words:
        location = locations[words[0]]
        base = locations[words[4]]
        row = [0]*size
        row[location] = 1
        row[base] = -1
        A.append(row)
        Bx.append(int(words[2].split(",")[0]))
        By.append(int(words[2].split(",")[1]))
    if 'between' in words:
        "A = 0.5B + 0.5C"
        location = locations[words[0]]
        pos1,pos2 = locations[words[3]],locations[words[5]]
        row = [0]*size
        row[location] = 1
        row[pos1],row[pos2] = -0.5,-0.5
        A.append(row)
        Bx.append(0)
        By.append(0)

A = Matrix(A)
Bx = Matrix(Bx)
By = Matrix(By)

variables = symbols(locationNames)
solutionX = linsolve((A, Bx), variables)
solutionY = linsolve((A, By), variables)
solutionX = dict(zip(variables, next(iter(solutionX))))
solutionY = dict(zip(variables, next(iter(solutionY))))

shovelX = int(solutionX[symbols("SHOVEL")])
shovelY = int(solutionY[symbols("SHOVEL")])

xX = int(solutionX[symbols("X")])
xY = int(solutionY[symbols("X")])

print("Part 1:",f"{shovelX},{shovelY}")
print("Part 1:",f"{xX},{xY}")
