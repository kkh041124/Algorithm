import sys
input = sys.stdin.readline
n=int(input())

li=[]
for i in range(n):
    x=int(input())
    li.append(x)
li.sort()
li.reverse()
for i in range(len(li)):
    print(li.pop())