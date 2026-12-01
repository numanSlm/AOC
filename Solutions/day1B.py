
from pathlib import Path

file_path = Path(__file__).resolve().parent.parent / "Data" / "Day1.txt"

with open(file_path) as f:
    data = [int(x) for x in f.read().splitlines()]

# count how many times each ID shows up
counts = {}

for id in data:
    if id not in counts:
        counts[id] = 0
    counts[id] += 1

bottom_3 = sorted(counts, key=counts.get)[:3]

# multiply them
ans = 1
for id in bottom_3:
    ans *= id

print(ans)
