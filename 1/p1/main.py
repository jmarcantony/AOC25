lines = 4432
curr = 50
p = 0

for x in range(lines):
    s = input()
    d = s[0]
    n = int(s[1:])
    if d == "R":
        curr += n
        curr %= 100
    else:
        curr -= n
        curr %= 100
    if curr == 0:
        p += 1
print(p)
