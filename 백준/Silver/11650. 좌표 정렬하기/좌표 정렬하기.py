import sys

n=int(sys.stdin.readline())
arr=[]
for i in range(n):
    arr_1=[]
    x,y=map(int,input().split())
    arr_1.append(x)
    arr_1.append(y)
    arr.append(arr_1)
arr.sort()
for x,y in arr:
    print(x,y)