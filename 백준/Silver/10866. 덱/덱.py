import sys
from collections import deque
n=int(sys.stdin.readline())
dq=deque()
for i in range(n):
    x=sys.stdin.readline()
    if "push_front" in x:
        push,n=x.split()
        dq.appendleft(n)
    elif "push_back" in x:
        push,n=x.split()
        dq.append(n)
    elif "pop_front" in x:
        if dq:
            print(dq[0])
            dq.popleft()
        else:
            print(-1)
    elif "pop_back" in x:
        if dq:
            print(dq[len(dq)-1])
            dq.pop()
        else:
            print(-1)
    elif "size" in x:
        print(len(dq))
    elif "empty" in x:
        if dq:
            print(0)
        else:
            print(1)
    elif "front" in x:
        if dq:
            print(dq[0])
        else:
            print(-1)
    elif "back" in x:
        if dq:
            print(dq[len(dq)-1])
        else:
            print(-1)