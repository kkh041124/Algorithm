n=int(input())
arr=[list(input()) for i in range(n)]

cnt=[0,0]
for i in range(n):
    row,collum=0,0

    for j in range(n):
        #row
        if arr[i][j]==".":
            row+=1
        else:
            row=0
        if row==2:
            cnt[0]+=1
        if arr[j][i]==".":
            collum+=1
        else:
            collum=0
        if collum==2:
            cnt[1]+=1
print(*cnt)