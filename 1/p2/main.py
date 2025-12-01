lines = 4432
curr = 50
p = 0

for x in range(lines):
    s = input()
    d = s[0]
    n = int(s[1:])
    if d == "R":
        for _ in range(n):
            curr += 1
            curr %= 100
            if curr == 0:
                p += 1
    else:
        for _ in range(n):
            curr -= 1
            curr %= 100
            if curr == 0:
                p += 1
print(p)
