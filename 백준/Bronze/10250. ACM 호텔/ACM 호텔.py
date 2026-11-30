t=int(input())
for x in range(t):
    h,w,n=map(int,input().split())
    list=[]
    a=0
    b=0
    for i in range(w):
        for j in range(h):
            list.append(f'{j+1}{str(i+1).zfill(2)}')
    print(list[n-1])