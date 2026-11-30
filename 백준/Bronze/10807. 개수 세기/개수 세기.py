N=int(input())
x=list(map(int, input().split()))
v=int(input())
sum=0
for i in range(N):
    if x[i]==v:
        sum += 1
print(sum)