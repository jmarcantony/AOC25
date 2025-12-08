rngm = True
lines = 1183

freshrng = []
avail = []

count = 0
for _ in range(lines):
    s = input()
    if s == "":
        rngm = False
        continue
    if rngm:
        a, b = list(map(int, s.split("-")))
        freshrng.append(range(a, b + 1))
    else:
        for r in freshrng:
            if int(s) in r:
                count += 1
                break
print(f"Fresh ingredients: {count}")
