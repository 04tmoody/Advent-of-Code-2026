with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

commands = lines[0][1:-1].split("] [")

buttons = []
for cmd in commands:
    if cmd=='oct' or cmd=='bksp':
        buttons.append((cmd,))
    elif "->" in cmd:
        buttons.append(('->',int(cmd.split("->")[0]),int(cmd.split("->")[1])))
    elif cmd[0] in '*/':
        buttons.append((cmd[0],int(cmd[1:])))
    else:
        buttons.append(('add',int(cmd)))

def process(buttons,start=0,part2=False):
    number = start
    for button in buttons:
        old_number = number
        cmd = button[0]
        if cmd=='add':
            number = number*10 + button[1]
        elif cmd=='*':
            number *= button[1]
        elif cmd=='/':
            number //= button[1]
        elif cmd=='->':
            number = int(str(number).replace(str(button[1]),str(button[2])))
        elif cmd=='oct':
            number = int(oct(number)[2:])
        elif cmd=='bksp':
            number //= 10
        if part2 and len(str(number))>4:
            number = old_number
    return number

results = set()

for b1 in buttons:
    for b2 in buttons:
        for b3 in buttons:
            result = process((b1,b2,b3))
            results.add(result)

print("Part 1:",sum(results))

visited = set()

toVisit = {0}

while len(toVisit)>0:
    number = toVisit.pop()
    if number in visited: continue
    visited.add(number)
    for btn in buttons:
        result = process((btn,),number,True)
        if result not in toVisit and result not in visited:
            toVisit.add(result)

print("Part 2:",sum(visited))