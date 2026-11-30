n=int(input())
arr=[1,2,3]

for i in range(n):
    x,y=map(int,input().split())
    if x>4 and y>4:
        print(-1)
    else:
        a=arr.index(x)
        b=arr.index(y)
        arr[a]=y
        arr[b]=x

print(arr[0])