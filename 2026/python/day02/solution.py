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

print(part1("input.txt"))