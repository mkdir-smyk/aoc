s = input().strip()

colors = "roygbv"

current = 0
total = 0

for ch in s:
    target = colors.index(ch)

    distance = (target - current - 1) % 6 + 1

    total += distance
    current = target

print(total)