n = int(input())
students = [input().strip() for _ in range(n)]
k = 1

while True:
    suffixes = [s[-k:] for s in students]
    if len(set(suffixes)) == n:
        print(k)
        break
    k += 1
