with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

instructions = {}
instructions_list = []
for line in lines:
    location = line.split(" ")[0]
    instruction = line.split(" ")[2:]
    instructions[location] = instruction
    if instruction[0]=='at':
        pos = tuple(int(n) for n in instruction[1].split(","))
        instructions_list.extend([
            ('at',location,pos)
        ])
    if instruction[1]=='from':
        offset = tuple(int(n) for n in instruction[0].split(","))
        instructions_list.extend([
            ('from',location,offset,instruction[2]),
            ('from',instruction[2],(-offset[0],-offset[1]),location)
        ])
    if instruction[0]=='between':
        instructions_list.extend([
            ('between',location,instruction[1],instruction[3]),
            ('extends',instruction[1],instruction[3],location),
            ('extends',instruction[3],instruction[1],location),
        ])
        for line2 in lines:
            if line2.split(" ")[0]==location: continue
            if line2.split(" ")[2]=='between':
                node1,node2 = line2.split(" ")[3],line2.split(" ")[5]
                if (node1==instruction[1] and node2==instruction[3]) or (node2==instruction[1] and node1==instruction[3]):
                    instructions_list.append(('equal',location,line2.split(" ")[0]))
                    instructions_list.append(('equal',line2.split(" ")[0],location))

positions = {}

def getPosition(location):
    if location in positions:
        return positions[location]
    instruction = instructions[location]
    if instruction[0]=='at':
        positions[location] = tuple(int(n) for n in instruction[1].split(","))
        return positions[location]
    if instruction[1]=='from':
        offset = tuple(int(n) for n in instruction[0].split(","))
        basePos = getPosition(instruction[2])
        positions[location] = (basePos[0]+offset[0],basePos[1]+offset[1])
        return positions[location]
    if instruction[0]=='between':
        pos1 = getPosition(instruction[1])
        pos2 = getPosition(instruction[3])
        positions[location] = ((pos1[0]+pos2[0])//2,(pos1[1]+pos2[1])//2)
        return positions[location]

shovel = getPosition("SHOVEL")
print("Part 1:",f"{shovel[0]},{shovel[1]}")

while False and 'X' not in positions:
    old_positions = len(positions)
    for i in range(len(instructions_list)-1,-1,-1):
        instruction = instructions_list[i]
        if instruction[1] in positions:
            del instructions_list[i]
            continue
        match instruction[0]:
            case 'equal':
                if instruction[2] not in positions: continue
                print(instruction)
                positions[instruction[1]] = positions[instruction[2]]
                del instructions_list[i]
            case 'at':
                positions[instruction[1]] = instruction[2]
                del instructions_list[i]
            case 'from':
                if instruction[3] not in positions: continue
                basePos = positions[instruction[3]]
                offset = instruction[2]
                positions[instruction[1]] = (basePos[0]+offset[0],basePos[1]+offset[1])
                del instructions_list[i]
            case 'between':
                if instruction[2] not in positions: continue
                if instruction[3] not in positions: continue
                pos1 = positions[instruction[2]]
                pos2 = positions[instruction[3]]
                positions[instruction[1]] = ((pos1[0]+pos2[0])//2,(pos1[1]+pos2[1])//2)
                del instructions_list[i]
            case 'extends':
                if instruction[2] not in positions: continue
                if instruction[3] not in positions: continue
                pos1 = positions[instruction[2]]
                pos2 = positions[instruction[3]]
                dx, dy = pos2[0]-pos1[0],pos2[1]-pos1[1]
                positions[instruction[1]] = (pos2[0]+dx,pos2[1]+dy)
                del instructions_list[i]
    if len(positions)==old_positions: break

x = positions.get('X', ("?","?"))
print("Part 2:",f"{x[0]},{x[1]}")

for i in instructions_list: print(i)

# 10757,10565
# Not Right