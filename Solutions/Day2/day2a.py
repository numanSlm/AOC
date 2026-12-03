
file_path = "Data/day2.txt"

with open(file_path) as f:
    data = f.read().strip()

# repeating waypoint pattern
colors = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

pos = 0
ans = 0

for color in data:
    # find how far the next waypoint is
    next_pos = colors[color]
    distance = (next_pos - pos % 6) % 6

    if distance == 0:
        distance = 6

    pos += distance
    ans += distance

print(ans)
