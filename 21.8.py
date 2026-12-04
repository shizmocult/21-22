n, m = map(int, input().split())

rebra = set()
multyrebra = False

for i in range(m):
    a, b = map(int, input().split())

    if (a, b) in rebra:
        multyrebra = True

    rebra.add((a, b))

if multyrebra:
    print("YES")
else:
    print("NO")
