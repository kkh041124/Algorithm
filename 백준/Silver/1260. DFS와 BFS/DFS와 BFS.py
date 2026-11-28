from collections import deque

n,m,v = map(int,input().split())
adj_list = [[] for _ in range(n+1)]
for _ in range(m):
    i, j = map(int,input().split())
    adj_list[i].append(j)
    adj_list[j].append(i)
for sub in adj_list:
    sub.sort()

dfs_bool = [False]*(n+1)
bfs_bool = [False]*(n+1)

def dfs(v):
    print(v, end =" ")
    dfs_bool[v] = True

    for x in adj_list[v]:
        if x:
            if dfs_bool[x] == False:
                dfs(x)

def bfs(v):
    Q = deque([v])

    while Q:
        vtx=Q.popleft()
        if not bfs_bool[vtx]:
            bfs_bool[vtx] = True
            print(vtx, end=" ")
            Q.extend([i for i in adj_list[vtx] if not bfs_bool[i]])


dfs(v)
print()
bfs(v)