"""

6 -> 1001 (2)
4 -> 101 (1)
2 -> 11 (0)

"""

import math

s = 0

for r in input().split(","):
    l, u = list(map(int, r.split("-")))
    for n in range(l, u + 1):
        if n == 0:
            continue
        y = math.floor(math.log10(n)) + 1
        if y % 2 != 0:
            continue
        x = int((y / 2) - 1)
        if n % int("1" + ("0" * x) + "1") == 0:
            print(f"{n} is invalid in range {l} to {u}")
            s += n
print("Final sum of invalids: ", s)
