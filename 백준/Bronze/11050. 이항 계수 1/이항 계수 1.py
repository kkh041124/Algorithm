def fac(n):
    if (n>1):
        return n*fac(n-1)
    else:
        return 1
n,k=map(int,input().split())

c=int(fac(n)/(fac(n-k)*fac(k)))
print(c)