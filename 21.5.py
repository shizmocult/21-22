n = int(input())

kilkist = 0

for i in range(n):
    ryadok = list(map(int, input().split()))
    if sum(ryadok) == 1:
        kilkist += 1

print(kilkist)
