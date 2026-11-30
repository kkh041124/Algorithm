import sys

n=int(sys.stdin.readline())
arr=[]
for i in range(n):
    x,y=input().split()
    x=int(x)
    arr.append([x,y])
arr.sort(key=lambda x:x[0])
for i in range(n):
    print(*arr[i])
            