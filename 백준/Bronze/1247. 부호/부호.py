import sys

arr=[]
cnt=0
while cnt<3:
    n=int(sys.stdin.readline())
    sum=0
    for i in range(n):
        sum+=int(sys.stdin.readline())
    if sum >0:
        arr.append('+')
    elif sum==0:
        arr.append(0)
    else:
        arr.append('-')
    cnt+=1
for i in arr:
    print(i)