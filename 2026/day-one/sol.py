from collections import Counter

def most_common(input):
    (v1, _), (v2, _), (v3, _) = Counter(input).most_common(3)
    return v1 * v2 * v3

def least_common(input):
    (v1, _), (v2, _), (v3, _) = Counter(input).most_common()[-3:]
    return v1 * v2 * v3

with open('input.txt', 'r') as f:
    input = [int(line.strip()) for line in f]

print(least_common(input))