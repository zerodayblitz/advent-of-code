from collections import Counter

def rank_ids(input):
    with open(input) as file:
        ids = file.read().splitlines()
    return Counter(ids).most_common()

def multiply_ids(pairs):
    product = 1
    for q, p in pairs:
        product *= int(q)
    return(product)

ranked = rank_ids('input.txt')
print(multiply_ids(ranked[:3]))
print(multiply_ids(ranked[-3:]))