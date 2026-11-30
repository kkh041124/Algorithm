n=int(input())
for i in range(1,n+1):
    sum_num=sum((map(int,str(i))))
    rst=sum_num+i
    if rst==n:
        print(i)
        break
    if i==n:
        print(0)