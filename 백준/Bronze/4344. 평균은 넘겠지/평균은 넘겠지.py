N=int(input())
for i in range(N):
    x=list(map(int,input().split()))
    n=x[0]
    mean=(sum(x[1:])/n)
    count = 0
    for j in x[1:]:
        if j>mean:
            count += 1
    sum_1 = (count/n)*100
    print(f'{sum_1:.3f}%')