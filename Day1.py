with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

counts = {}

for line in lines:
    n = int(line)
    if n not in counts:
        counts[n] = 0
    counts[n] += 1

ranking = [(c[1],c[0]) for c in counts.items()]

ranking = sorted(ranking, reverse=True)

print("Part 1:",ranking[0][1]*ranking[1][1]*ranking[2][1])
print("Part 2:",ranking[-1][1]*ranking[-2][1]*ranking[-3][1])