import sys

lines = int(sys.argv[1])
# lines = 142
rows = [list(input()) for _ in range(lines)]
splits = 0


def start(row, col):
    global splits
    # if row >= lines:
    #     return
    # if rows[row][col] == "^":
    #     splits += 1
    #     if rows[row][col - 1] != "|":
    #         start(row, col - 1)
    #     if rows[row][col + 1] != "|":
    #         start(row, col + 1)
    # rows[row][col] = "|"
    # start(row + 1, col)
    while row < lines:
        if rows[row][col] == "|":
            break
        if rows[row][col] == "^":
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
