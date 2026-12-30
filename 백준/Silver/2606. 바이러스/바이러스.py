import sys
input = sys.stdin.readline

def dfs(v):
    global cnt
    visited[v] = True
    for x in adj_list[v]:
        if x:
            if visited[x] == False:
                cnt += 1
                dfs(x)


n = int(input())
m = int(input())
adj_list = [[] for _ in range(n+1)]
cnt = 0
for i in range(m):
    x, y = map(int, input().split())
    adj_list[x].append(y)
    adj_list[y].append(x)

visited = [False]*(n+1)

dfs(1)
print(cnt)