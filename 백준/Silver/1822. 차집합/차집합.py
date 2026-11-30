n,m=map(int,input().split())
a=set(list(map(int,input().split())))
b=set(list(map(int,input().split())))
a_b=a-b
print(len(a_b))
sum=sorted(a_b)
if len(sum)!=0:
  print(*sum)