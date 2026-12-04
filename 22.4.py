n, m, s, f, k = map(int, input().split())

graf = [[] for _ in range(n + 1)]

for i in range(m):
    a, b = map(int, input().split())
    graf[a].append(b)

vidvidani = [False] * (n + 1)
kilkist = 0

def dfs(v, dni):
    global kilkist

    if dni > k:
        return

    if v == f:
        kilkist += 1
        return

    vidvidani[v] = True

    for susid in graf[v]:
        if not vidvidani[susid]:
            dfs(susid, dni + 1)

    vidvidani[v] = False

dfs(s, 0)

print(kilkist)
