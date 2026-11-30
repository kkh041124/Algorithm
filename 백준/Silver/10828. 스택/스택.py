import sys
n=int(sys.stdin.readline())
stc=[]
for i in range(n):
    a=sys.stdin.readline()
    if "push" in a:
        push,n=a.split()
        stc.append(int(n))
    elif "pop" in a:
        if len(stc)==0:
            print(-1)
        else:
            print(stc.pop())
    elif "size" in a:
        print(len(stc))
    elif "empty" in a:
        if len(stc)==0:
            print(1)
        else:
            print(0)
    else:
        if len(stc)==0:
            print(-1)
        else:
            print(stc[-1])