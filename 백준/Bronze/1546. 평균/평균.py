n=int(input())
x=list(map(int,input().split()))
max=max(x)
y=[]
for i in x:
    y.append(i/max*100)
q=sum(y)/n
print(q)