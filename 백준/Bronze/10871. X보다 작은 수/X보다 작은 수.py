a,b = map(int,input().split())
x=list(map(int, input().split()))
z=[]
for i in range(a):
  if x[i]<b:
    z.append(x[i])
print(*z)