from collections import deque
n=int(input())
list=[]
x=deque()
for i in range(1,n+1):
    x.append(i)
while len(x)>1:
    list.append(x.popleft())
    x.append(x.popleft())
list.append(x[0])
print(*list)