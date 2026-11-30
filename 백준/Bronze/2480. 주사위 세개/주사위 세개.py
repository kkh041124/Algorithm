x,y,z=map(int,input().split())

if x==y==z:
    print(10000+x*1000)
elif x==y:
    print(1000+100*x)
elif x==z:
    print(1000+100*x)
elif y==z:
    print(1000+100*y)
else:
    print(100*max(x,y,z))
