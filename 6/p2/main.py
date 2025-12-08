lines = 4
rows = []
for _ in range(lines):
    rows.append(
        list(map(int, [x.strip() for x in input().split(" ") if x.strip() != ""]))
    )
ops = [x.strip() for x in input().split(" ") if x.strip() != ""]
z = 0
for i, op in enumerate(ops):
    total = 0
    if op == "*":
        total = 1
    for j in range(lines):
        if op == "*":
            total *= rows[j][i]
        else:
            total += rows[j][i]
    z += total
print(z)
