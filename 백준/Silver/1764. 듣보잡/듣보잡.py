n,m=map(int,input().split())
a=set()
for i in range(n):
    a.add(input())
b=set()
for i in range(m):
    b.add(input())
sum=sorted(list(a&b))
print(len(sum))
for i in sum:
    print(i)