num=list(map(int,input().split()))
i=1
while True:
    cnt=0
    i+=1
    for n in num:
        if i%n==0:
            cnt+=1
    if cnt>=3:
        break
print(i)