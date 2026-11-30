n,m=map(int,input().split())
arr = list(map(int, input().split(',')))
for i in range(m):
    x=[arr[j+1]-arr[j] for j in range(len(arr)-1)]
    arr=x
print(*arr,sep=',')