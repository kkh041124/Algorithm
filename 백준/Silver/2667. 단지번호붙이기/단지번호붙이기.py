n = int(input())
map = [list(map(int, input().strip())) for i in range(n)]
visted = [[False]*n for _ in range(n)]
result = []
cnt = 0


# 상하좌우
dy=[-1,1,0,0] 
dx=[0,0,-1,1]

def dfs(y, x):
    global cnt
    cnt += 1
    for k in range(4):
        ny = y + dy[k]
        nx = x + dx[k]
        if 0 <= ny < n and 0 <= nx < n:
            if map[ny][nx] ==1 and visted[ny][nx]==False:
                visted[ny][nx] = True
                dfs(ny, nx)


for j in range(n):
    for i in range(n):
        if map[j][i] == 1 and visted[j][i] == False:
            visted[j][i] = True
            cnt = 0
            dfs(j,i)
            result.append(cnt)
result.sort()
print(len(result))

for i in result:
    print(i)