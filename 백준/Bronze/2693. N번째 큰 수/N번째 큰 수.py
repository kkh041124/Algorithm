n=int(input())

arr=[]
for i in range(n):
    a=list(map(int,input().split()))
    arr.append(a)
ans=[]
for i in range(n):
    ans.append(sorted(arr[i]))
for i in range(n):
    print(ans[i][-3])