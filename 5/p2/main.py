lines = 1183

rngs = []

for _ in range(lines):
    s = input()
    if s == "":
        break
    a, b = list(map(int, s.split("-")))
    rngs.append((a, b))
swapped = True
while swapped:
    swapped = False
    for i in range(1, len(rngs)):
        if rngs[i][0] < rngs[i - 1][0]:
            swapped = True
            rngs[i], rngs[i - 1] = rngs[i - 1], rngs[i]

total = 0
consider = set()
z = 0
while z < len(rngs) - 1:
    if rngs[z + 1][0] <= rngs[z][1]:
        consider.add(rngs[z])
        consider.add(rngs[z + 1])
        z += 1
        continue
    if consider:
        total += max(x[1] for x in consider) - min(x[0] for x in consider) + 1
        consider.clear()
    else:
        total += rngs[z][1] - rngs[z][0] + 1
    z += 1
if consider:
    total += max(x[1] for x in consider) - min(x[0] for x in consider) + 1
else:
    total += rngs[-1][1] - rngs[-1][0] + 1

print(total)
