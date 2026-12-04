n, m = map(int, input().split())

stupeni = [0] * n

for i in range(m):
    a, b = map(int, input().split())
    stupeni[a - 1] += 1
    stupeni[b - 1] += 1

for i in range(n):
    print(stupeni[i])
