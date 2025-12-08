lines = 4
rows = []
end = -1
for _ in range(lines):
    s = input()
    end = max(end, len(s))
    rows.append(s)
ops = [x.strip() for x in input().split(" ") if x.strip() != ""]
z = len(ops) - 1
res = [0 for _ in range(len(ops))]
for i in range(end - 1, -1, -1):
    col = []
    for j in range(lines - 1, -1, -1):
        col.append(rows[j][i])
    blank = True
    for c in col:
        if c != " ":
            blank = False
            break
    if blank:
        z -= 1
        continue
    n = 0
    p = 1
    for c in col:
        if c != " ":
            n += p * int(c)
            p *= 10
    a = len(ops) - 1 - z
    if ops[z] == "*":
        if res[a] == 0:
            res[a] = n
        else:
            res[a] *= n
    else:
        res[a] += n
print(sum(res))
