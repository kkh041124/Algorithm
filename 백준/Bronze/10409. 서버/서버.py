n,T= map(int,input().split())
arr= list(map(int,input().split()))

cnt = 0
sum_t= 0
for item in arr:
    if (sum_t+item)<= T:
        sum_t+=item
        cnt+=1
    else:
        break
print(cnt)

