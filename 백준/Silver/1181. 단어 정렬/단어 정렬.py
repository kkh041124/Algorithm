import sys

n=int(sys.stdin.readline())
arr=[]
for i in range(n):
    str=input()
    arr.append(str)
arr=list(set(arr))
arr.sort()
arr.sort(key=lambda x:len(x))
for i in (arr):
    print(i)