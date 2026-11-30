x=[]
for i in range(10):
    a=int(input())
    p=a%42
    x.append(p)
print(len(set(x)))