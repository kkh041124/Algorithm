import sys
from collections import Counter

n=int(sys.stdin.readline())
arr=[]
for i in range(n):
    arr.append(int(sys.stdin.readline()))
#1
print(round(sum(arr)/n))
#2
arr.sort()
print(arr[n//2])
#3
li=Counter(arr).most_common()
if len(li)>1 and li[0][1]==li[1][1]:
    print(li[1][0])
else:
    print(li[0][0])
#4
print(max(arr)-min(arr))
