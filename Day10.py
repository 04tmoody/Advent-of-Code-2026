with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

regionLines = [region.split("\n") for region in "\n".join(lines).split("\n\n")]
