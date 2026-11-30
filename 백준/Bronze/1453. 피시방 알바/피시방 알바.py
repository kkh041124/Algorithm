n=int(input())
arr=list(map(int,input().split()))
cnt=0
seat=[]
for i in range(n):
    if arr[i] in seat:
        cnt+=1
    else:
        seat.append(arr[i])
print(cnt)