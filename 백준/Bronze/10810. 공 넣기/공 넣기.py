N, M = map(int, input().split())
list = [0 for i in range(N)]
for f in range(M):
    i, j ,k=map(int,input().split())
    for s in range(i,j+1):
        list[s-1]=k
print(*list)