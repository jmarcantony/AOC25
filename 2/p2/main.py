"""

6 -> 1001 (2)
4 -> 101 (1)
2 -> 11 (0)

"""

s = 0

for r in input().split(","):
    l, u = list(map(int, r.split("-")))
    for n in range(l, u + 1):
        x = str(n)
        l = len(x) // 2
        for window in range(1, l + 1):
            sub = x[:window]
            isrep = True
            if len(x) % window != 0:
                continue
            for i in range(window, len(x), window):
                curr = x[i : i + window]
                if curr != sub:
                    isrep = False
            if isrep:
                s += n
                break
print("Final sum of invalids: ", s)
