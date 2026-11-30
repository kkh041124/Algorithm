a,b=map(int,input().split())
if a>b:
    a,b=b,a
print(int(((a+b)*(b-a+1))//2))