m=int(input())
n=int(input())
sum=0
arr=[]
def sosu(n):
    if n==1:
        return False
    for i in range(2,n):
        if(n%i==0):
            return False
    return True

for i in range(m,n+1):
    if(sosu(i)):
        sum+=i
        arr.append(i)
if not arr:
    print(-1)
else:
    arr.sort()
    print(sum)
    print(arr[0])