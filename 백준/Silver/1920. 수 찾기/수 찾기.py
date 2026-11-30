n=int(input())
arr=set(map(int,input().split()))
m=int(input())
vs_arr=list(map(int,input().split()))

for i in vs_arr:
    if i in arr:
        print(1)
    else:
        print(0)