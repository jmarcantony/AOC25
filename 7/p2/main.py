import sys

lines = int(sys.argv[1])
rows = [list(input()) for _ in range(lines)]
splits = 0
times = 0


def start(row, col):
    global splits, times
    while row < lines:
        if rows[row][col] == "|":
            break
        if rows[row][col] == "^":
            times += 2
            splits += 1
            if rows[row][col + 1] != "|":
                start(row, col + 1)
            if rows[row][col - 1] != "|":
                start(row, col - 1)
            break
        rows[row][col] = "|"
        row += 1


start(0, rows[0].index("S"))
for row in rows:
    print("".join(row))
print(splits)
print(times - 2)
