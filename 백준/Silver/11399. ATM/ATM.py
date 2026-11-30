n=int(input())
arr = list(map(int,input().split()))
arr.sort()
weight =0
for i in range(n+1):
    for j in range(i):
        weight+=arr[j]
        
print(weight)