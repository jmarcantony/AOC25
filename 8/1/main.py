BOXES = 1000
SIZE = 1000
coords = [tuple(map(int, input().split(","))) for _ in range(BOXES)]
distances = []


def exists(g, s, y):
    if s == y:
        return True
    q = [s]
    visited = []
    while q:
        n = q[0]
        q = q[1:]
        visited.append(n)
        for x in g[n]:
            if x not in visited and x not in q:
                if x == y:
                    return True
                q.append(x)
    return False


def getsize(g, s):
    q = [s]
    visited = []
    while q:
        n = q[0]
        q = q[1:]
        visited.append(n)
        for x in g[n]:
            if x not in visited and x not in q:
                q.append(x)
    return len(visited)


shorts = set()
for i, c1 in enumerate(coords):
    for j, c2 in enumerate(coords):
        if i == j:
            continue
        d = (
            ((c1[0] - c2[0]) ** 2) + ((c1[1] - c2[1]) ** 2) + ((c1[2] - c2[2]) ** 2)
        ) ** 0.5
        if (c1, c2) not in shorts:
            shorts.add((c1, c2))
            shorts.add((c2, c1))
            distances.append(((c1, c2), d))

distances.sort(key=lambda x: x[1])
graph = {x: set() for x in coords}
for i in range(SIZE):
    a = distances[i][0][0]
    b = distances[i][0][1]
    graph[a].add(b)
    graph[b].add(a)
seen = set()
sizes = []
for n in graph.keys():
    c = False
    for x in seen:
        if exists(graph, x, n):
            c = True
    if c:
        continue
    seen.add(n)
    sizes.append(getsize(graph, n))
sizes.sort()
print(sizes[-1] * sizes[-2] * sizes[-3])
