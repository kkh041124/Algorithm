def fac(i):
    if i<1:
        return 1
    else:
        return fac(i-1)*i
n=int(input())
for i in range(n):
    r,n=map(int,input().split())
    x=fac(n)/(fac(r)*fac(n-r))
    print(int(x))