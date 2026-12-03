def part1(input):
    position = 0
    end = 0
    total = 0
    track = 'roygbv'
    with open(input) as file:
        content = file.read()

    def distance(begin, end):
        diff = abs(begin - end)

    def end(content):
        for letter in content:
            if letter == 'r':
                end = 0
            elif letter == 'y':
                end = 2
            elif letter == 'g':
                end = 3
            elif letter == 'v':
                end = 5
            total += abs(position - end)
        return end
            
    return distance(position)