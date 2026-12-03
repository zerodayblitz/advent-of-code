def part1(input):
    with open(input) as file:
        content = file.read().strip()

    def final(content):
        position = 0
        end = 0
        total = 0
        for letter in content:
            if letter == "r": end = 0
            elif letter == "o": end = 1
            elif letter == "y": end = 2
            elif letter == "g": end = 3
            elif letter == "b": end = 4
            elif letter == "v": end = 5

            if end == position:
                distance = 6
            else:
                distance = (end - position) % 6

            total += distance
            position = end
        return total
    return final(content)

def part2(input):
    r = 0
    o = 0
    y = 0
    g = 0
    b = 0
    v = 0
    with open(input) as file:
        content = file.read().strip()

    for letter in content:
        if letter == 'r': r += 1
        elif letter == 'o': o += 1
        elif letter == 'y': y += 1
        elif letter == 'g': g += 1
        elif letter == 'b': b += 1
        elif letter == 'v': v += 1

    total = (r * 6) + ((o*6)-1) + ((y*6)-1) + ((g*6)-1) + ((b*6)-1) + ((v*6)-1)
    return total        

print(part1("input.txt"))
print(part2("input.txt"))