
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

# sort by frequency and grab the top 3
top_3 = sorted(counts, key=counts.get, reverse=True)[:3]

# multiply them
ans = 1
for id in top_3:
    ans *= id

print(ans)
