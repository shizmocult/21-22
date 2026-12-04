n, m = map(int, input().split())

rebra = set()

for i in range(m):
    a, b = map(int, input().split())
    rebra.add((min(a, b), max(a, b)))

if len(rebra) == n * (n - 1) // 2:
    print("YES")
else:
    print("NO")
