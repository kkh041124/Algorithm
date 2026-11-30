n=int(input())
list=[input() for i in range(n)]
list.sort()
x=0
for i in list:
    if list.count(i)>x:
        x=list.count(i)
        c=i
print(c)