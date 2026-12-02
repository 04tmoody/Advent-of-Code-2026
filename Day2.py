import itertools

with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]
line = lines[0]

def get_distance(line):
    letters = "roygbv"
    total = 0
    current_color = 0
    for c in line:
        new_color = letters.index(c)
        diff = ((new_color-1)-current_color)%len(letters)+1
        current_color = new_color
        total+=diff
    return total

print("Part 1:",get_distance(line))

present_letters = set(line)
best_order=''.join(present_letters)
best_dist=0
for order in itertools.permutations(present_letters):
    order = ''.join(order)
    order_dist = get_distance(order)
    if order_dist>best_dist:
        best_dist = order_dist
        best_order = order

line = list(line)
sorted_line = sorted(line, key=lambda c: best_order.index(c))
line = ''.join(sorted_line)

print("Part 2:",get_distance(sorted_line))