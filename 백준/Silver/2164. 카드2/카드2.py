from collections import deque
n=int(input())

x=deque()
for i in range(1,n+1):
    x.append(i)
while len(x)>1:
    x.popleft()
    x.append(x.popleft())
print(x[0])