n=int(input())
arr=list(map(int,input().split()))
orr=[]
temp=0

for i in range(1,n):
    if arr[i]>arr[i-1]:
        temp+=arr[i]-arr[i-1]
        if i==n-1:
            orr.append(temp)
    else:
        orr.append(temp)
        temp=0
print(max(orr))