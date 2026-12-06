from collections import Counter

ORDER = "roygbv"

def get_distance(start, end):
    return (ORDER.index(end) - ORDER.index(start)) % 6 or 6

def part_one(data):
    curr = 'r'
    distance = 0
    for instruction in data:
        distance += get_distance(curr, instruction)
        curr = instruction
    return distance

def part_two(data):
    remaining = Counter(data)
    position = 'r'
    total = 0
    for _ in range(len(data)):
        i = ORDER.index(position)
        for back in range(6):
            colour = ORDER[(i - back) % 6]
            if remaining[colour]:
                break
        remaining[colour] -= 1
        total += get_distance(position, colour)
        position = colour
    return total


with open('input.txt') as f:
    data = f.read().strip()

print(part_two(data))