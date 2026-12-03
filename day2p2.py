s = input().strip()

colors = "roygbv"
count = [s.count(ch) for ch in colors]

current = 0
total = 0

while sum(count) > 0:
    best = -1
    max_dist = -1

    for i in range(6):
        if count[i] > 0:
            distance = (i - current - 1) % 6 + 1

            if distance > max_dist:
                max_dist = distance
                best = i

    total += max_dist
    current = best
    count[best] -= 1

print(total)