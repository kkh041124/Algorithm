from collections import deque
import sys

que=deque([])
n=int(sys.stdin.readline())
for i in range(n):
    x=sys.stdin.readline()
    if "push" in x:
        push,n=x.split()
        que.append(int(n))
    elif "pop" in x:
        if len(que)==0:
            print(-1)
        else:
            print(que.popleft())
    elif "size" in x:
        print(len(que))
    elif "empty" in x:
        if len(que)==0:
            print(1)
        else:
            print(0)
    elif "front" in x:
        if len(que)==0:
            print(-1)
        else:
            print(que[0])
    elif "back" in x:
        if len(que)==0:
            print(-1)
        else:
            print(que[-1])