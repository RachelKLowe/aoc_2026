from typing import NamedTuple

class Entry(NamedTuple):
    value: float
    count: float

def solve(data, sort_direction="Part 1"):
    entries = []
    for entry in set(data):
        entries.append(Entry(value=entry, count=data.count(entry)))
    entries.sort(key=lambda x: x.count, reverse=sort_direction == "Part 1")
    return entries[0].value * entries[1].value * entries[2].value

if __name__ == "__main__":
    with open("src/day1/full_data") as f:
        data = f.readlines()
    data = [int(x.strip()) for x in data]  # Convert strings to integers
    print(solve(data, sort_direction="Part 1"))
    print(solve(data, sort_direction="Part 2"))