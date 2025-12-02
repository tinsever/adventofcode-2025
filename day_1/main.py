dial = 50
zero_count = 0

with open("input.txt") as puzzle_input:
    for x in puzzle_input: 
        if x.startswith("L"):
            dial = (dial - int(x[1:])) % 100
        elif x.startswith("R"):
            dial = (dial + int(x[1:])) % 100

        if dial == 0:
            zero_count += 1

print('Solution is: ', zero_count)