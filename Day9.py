import pygame, sys, json

with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

with open("Day9Code.json", "r") as file:
    saveCode = file.read()

WIDTH = len(lines[0])
HEIGHT = len(lines)

letters = ".|-F7LJ"
letters = ".│─┌┐└┘"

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


pygame.init()

SIZE = 20
FULL_W, FULL_H = WIDTH * SIZE, HEIGHT * SIZE

# Cap the actual window size so it fits on your monitor (adjust 1000x800 as needed)
WIN_W = min(FULL_W, 1000)
WIN_H = min(FULL_H, 600)

screen = pygame.display.set_mode((WIN_W, WIN_H))
canvas = pygame.Surface((FULL_W, FULL_H)) # Full-sized grid surface
pygame.display.set_caption("AoC 2026 Day 9 Part 2")

# Colors and Font
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (120, 120, 120)
RED = (220, 50, 50)
GREEN = (50, 150, 50)
LIGHTGREEN = (200, 255, 200)
THICKNESS = 3
font = pygame.font.SysFont(None, 32)
square = (-1, -1)
dragged = []
if saveCode!="":
    pieces = {tuple(k): v for k, v in json.loads(saveCode)}
else:
    pieces = {}

scroll_x, scroll_y = 0, 0
SCROLL_SPEED = SIZE * 2  # Scrolls 2 grid cells per wheel tick

clock = pygame.time.Clock()

connected = set()
def addToConnected(pos, direction=4):
    stack = [(pos, direction)]
    while stack:
        pos, direction = stack.pop()
        if pos in connected: continue
        if pos not in connections or pos in walls: continue
        shape = pieces[pos] if pos in pieces else getShape(pos)
        if shape == 0: continue
        if direction == 0 and shape not in (2, 4, 6): continue
        if direction == 1 and shape not in (1, 3, 4): continue
        if direction == 2 and shape not in (2, 3, 5): continue
        if direction == 3 and shape not in (1, 5, 6): continue
        connected.add(pos)
        x, y = pos
        if shape in (1, 5, 6):
            stack.append(((x, y-1), 1))
        if shape in (1, 3, 4):
            stack.append(((x, y+1), 3))
        if shape in (2, 4, 6):
            stack.append(((x-1, y), 2))
        if shape in (2, 3, 5):
            stack.append(((x+1, y), 0)) 

goal = WIDTH*HEIGHT - "".join(lines).count("#")

ended = False

space_pressed = False

piecesNeeded = sum(
    1 for node in connections
    if node not in walls and getShape(node) == 0
)

previousPieces = None

while not ended:
    if pieces != previousPieces:
        connected.clear()
        addToConnected((0, 0))
        previousPieces = pieces.copy()

    placementProgress = 100 * len(pieces) / piecesNeeded if piecesNeeded else 100
    connectionProgress = 100 * len(connected) / goal if goal else 100

    pygame.display.set_caption(
        f"AoC 2026 Day 9 Part 2 | "
        f"Placed: {len(pieces)}/{piecesNeeded} ({placementProgress:.1f}%) | "
        f"Connected: {len(connected)}/{goal} ({connectionProgress:.1f}%)"
    )

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            ended = True
            break
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                pieces = {}
            elif event.key == pygame.K_SPACE:
                space_pressed = True
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_SPACE:
                space_pressed = False
        elif event.type == pygame.MOUSEWHEEL:
            keys = pygame.key.get_pressed()
            # Hold Shift to scroll horizontally, otherwise scroll vertically
            if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
                scroll_x -= event.y * SCROLL_SPEED
            else:
                scroll_y -= event.y * SCROLL_SPEED
                scroll_x += event.x * SCROLL_SPEED # Supports trackpad horizontal swipe

    if len(connected)==goal and not space_pressed: continue
    if ended: break

    # Clamp scrolling so you can't scroll past the grid edges
    scroll_x = max(0, min(scroll_x, max(0, FULL_W - WIN_W)))
    scroll_y = max(0, min(scroll_y, max(0, FULL_H - WIN_H)))

    # 1. Get mouse position and adjust it by the scroll offset
    raw_mouse_pos = pygame.mouse.get_pos()
    mouse_pos = (raw_mouse_pos[0] + scroll_x, raw_mouse_pos[1] + scroll_y)
    mouse_buttons = pygame.mouse.get_pressed()
    is_mouse_down = any(mouse_buttons)

    # 2. Draw everything onto the full-sized 'canvas' instead of 'screen'
    canvas.fill(WHITE)
    for y in range(HEIGHT):
        for x in range(WIDTH):
            pygame.draw.rect(canvas, GRAY, (x*SIZE, y*SIZE, SIZE, SIZE), 1)
            shape = getShape((x, y)) # 0 .   1 │    2 ─    3 ┌    4 ┐    5 └    6 ┘ 
            edgeColor = BLACK
            if (x, y) in walls:
                pygame.draw.rect(canvas, BLACK, (x*SIZE, y*SIZE, SIZE, SIZE))
            elif shape == 0 and (x, y) == square:
                pygame.draw.rect(canvas, GRAY, (x*SIZE, y*SIZE, SIZE, SIZE))

            if (x, y) in connected:
                edgeColor = GREEN
                pygame.draw.rect(canvas, LIGHTGREEN, (x*SIZE, y*SIZE, SIZE, SIZE))
                pygame.draw.rect(canvas, GRAY, (x*SIZE, y*SIZE, SIZE, SIZE), 1)

            if (x, y) in pieces:
                edgeColor = RED
                shape = pieces[(x, y)]

            
            if shape == 1:
                pygame.draw.line(canvas, edgeColor, ((x+0.5)*SIZE, y*SIZE), ((x+0.5)*SIZE, (y+1)*SIZE), THICKNESS)
            if shape == 2:
                pygame.draw.line(canvas, edgeColor, ((x+0)*SIZE, (y+0.5)*SIZE), ((x+1)*SIZE, (y+0.5)*SIZE), THICKNESS)
            if shape == 3:
                pygame.draw.line(canvas, edgeColor, ((x+0.5)*SIZE, (y+1)*SIZE), ((x+0.5)*SIZE, (y+0.5)*SIZE), THICKNESS)
                pygame.draw.line(canvas, edgeColor, ((x+0.5)*SIZE, (y+0.5)*SIZE), ((x+1)*SIZE, (y+0.5)*SIZE), THICKNESS)
            if shape == 4:
                pygame.draw.line(canvas, edgeColor, ((x+0.5)*SIZE, (y+1)*SIZE), ((x+0.5)*SIZE, (y+0.5)*SIZE), THICKNESS)
                pygame.draw.line(canvas, edgeColor, ((x+0.5)*SIZE, (y+0.5)*SIZE), ((x+0)*SIZE, (y+0.5)*SIZE), THICKNESS)
            if shape == 5:
                pygame.draw.line(canvas, edgeColor, ((x+0.5)*SIZE, (y+0)*SIZE), ((x+0.5)*SIZE, (y+0.5)*SIZE), THICKNESS)
                pygame.draw.line(canvas, edgeColor, ((x+0.5)*SIZE, (y+0.5)*SIZE), ((x+1)*SIZE, (y+0.5)*SIZE), THICKNESS)
            if shape == 6:
                pygame.draw.line(canvas, edgeColor, ((x+0.5)*SIZE, (y+0)*SIZE), ((x+0.5)*SIZE, (y+0.5)*SIZE), THICKNESS)
                pygame.draw.line(canvas, edgeColor, ((x+0.5)*SIZE, (y+0.5)*SIZE), ((x+0)*SIZE, (y+0.5)*SIZE), THICKNESS)

    square = (mouse_pos[0] // SIZE, mouse_pos[1] // SIZE)

    # Check bounds against canvas size instead of screen size
    if is_mouse_down and not (mouse_pos[0] < 0 or mouse_pos[1] < 0 or mouse_pos[0] >= FULL_W or mouse_pos[1] >= FULL_H):
        if len(dragged) == 0 or dragged[0] != square:
            dragged.insert(0, square)
            if len(dragged) > 3:
                del dragged[3]
            if len(dragged) == 3: # 0 .   1 │    2 ─    3 ┌    4 ┐    5 └    6 ┘ 
                if getShape(dragged[1]) != 0: continue
                if dragged[1] in walls: continue

                dx1 = dragged[2][0] - dragged[1][0]
                dy1 = dragged[2][1] - dragged[1][1]
                dx2 = dragged[1][0] - dragged[0][0]
                dy2 = dragged[1][1] - dragged[0][1]
                
                if dx1 == 0 and dx2 == 0 and dy1 == dy2:
                    pieces[dragged[1]] = 1
                if dy1 == 0 and dy2 == 0 and dx1 == dx2:
                    pieces[dragged[1]] = 2
                if (dx1 == -1 and dy1 == 0 and dx2 == 0 and dy2 == 1) or (dx1 == 0 and dy1 == -1 and dx2 == 1 and dy2 == 0):
                    pieces[dragged[1]] = 6
                if (dx1 == 1 and dy1 == 0 and dx2 == 0 and dy2 == 1) or (dx1 == 0 and dy1 == -1 and dx2 == -1 and dy2 == 0):
                    pieces[dragged[1]] = 5
                if (dx1 == -1 and dy1 == 0 and dx2 == 0 and dy2 == -1) or (dx1 == 0 and dy1 == 1 and dx2 == 1 and dy2 == 0):
                    pieces[dragged[1]] = 4
                if (dx1 == 1 and dy1 == 0 and dx2 == 0 and dy2 == -1) or (dx1 == 0 and dy1 == 1 and dx2 == -1 and dy2 == 0):
                    pieces[dragged[1]] = 3
    else:
        dragged = []

    # 3. Blit the visible slice of 'canvas' onto 'screen'
    screen.blit(canvas, (0, 0), (scroll_x, scroll_y, WIN_W, WIN_H))

    # 4. Draw scroll bars if the grid is larger than the window
    if FULL_H > WIN_H:
        bar_h = max(20, WIN_H * (WIN_H / FULL_H))
        bar_y = (scroll_y / (FULL_H - WIN_H)) * (WIN_H - bar_h)
        pygame.draw.rect(screen, DARK_GRAY, (WIN_W - 10, bar_y, 8, bar_h), border_radius=4)

    if FULL_W > WIN_W:
        bar_w = max(20, WIN_W * (WIN_W / FULL_W))
        bar_x = (scroll_x / (FULL_W - WIN_W)) * (WIN_W - bar_w)
        pygame.draw.rect(screen, DARK_GRAY, (bar_x, WIN_H - 10, bar_w, 8), border_radius=4)

    # 5. Update display
    pygame.display.flip()
    clock.tick(60)

total = 0
for y, row in enumerate(lines):
    for x, c in enumerate(row):
        baseCost = costs[getShape((x,y))] if (x,y) not in pieces else costs[pieces[(x,y)]]
        cost = baseCost * ((y+1)+x*1000)
        total += cost

print("Part 2:",total)
with open("Day9Code.json", "w", encoding="utf-8") as file:
    json.dump(list(pieces.items()), file, indent=4)