n=int(input())
result = []
for i in range(n):
    x,y,z = map(int,input().split())
    if x==y and x==z and y==z:
        result.append(10000+x*1000)
    elif x==y or x==z or y==z:
        if x==y or x==z:
            result.append(1000+100*x)
        else:
            result.append(1000+100*y)
    else:
        result.append(max(x,y,z)*100)

print(max(result))