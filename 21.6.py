n, m = map(int, input().split())

vhid = [0] * n
vyhid = [0] * n

for i in range(m):
    a, b = map(int, input().split())
    vyhid[a - 1] += 1
    vhid[b - 1] += 1

for i in range(n):
    print(vhid[i], vyhid[i])
