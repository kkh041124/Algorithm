arr = [list(map(int, input().split())) for _ in range(5)]

ls = []

for i in range(5):
    total = 0
    for j in arr[i]:
        total += j
    ls.append(total)
print(ls.index(max(ls))+1, end=" ")
print(max(ls), end=" ")