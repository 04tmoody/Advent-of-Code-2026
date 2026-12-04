with open("input.txt", "r") as file:
    lines = [line.rstrip() for line in file]

def generates(pattern,barcode):
    new_pattern = ""
    for i in range(len(pattern)):
        if pattern[i]=="?":
            future_letters = [barcode[j] for j in range(i,len(barcode),len(pattern)) if barcode[j]!="?"]
            if len(future_letters)>0:
                new_pattern+=future_letters[0]
            else:
                new_pattern+="?"
        else:
            new_pattern+=pattern[i]
    pattern=new_pattern
    for i in range(len(barcode)):
        barcode_letter = barcode[i]
        pattern_letter = pattern[i%len(pattern)]
        if barcode_letter!="?" and barcode_letter!=pattern_letter:
            return False
    return True

big_barcode = "".join(lines)

part1 = 0
part2 = 0
for barcode in lines+[big_barcode]:
    pattern = barcode[0]
    added_letters = 1
    while not generates(pattern,barcode):
        pattern = pattern + barcode[added_letters]
        added_letters+=1
    if barcode==big_barcode:
        part2 = len(pattern)
    else:
        part1+=len(pattern)

print("Part 1:",part1)
print("Part 2:",part2)