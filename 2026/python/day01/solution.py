def part1(input):
    with open(input) as file:
        content = file.read()
    split = content.splitlines()

    count = {}

    for value in split:
        if value in count:
            count[value] += 1
        else:
            count[value] = 1

    def get_count(id):
        return count[id]

    ranked = sorted(count, key=get_count, reverse=True)

    top_three = ranked[:3]

    sum = int(top_three[0]) * int(top_three[1]) * int(top_three[2])
    return sum

print(part1('input.txt'))