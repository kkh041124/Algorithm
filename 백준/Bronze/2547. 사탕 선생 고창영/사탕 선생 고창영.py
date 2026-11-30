n=int(input())
for i in range(n):
    p=input()
    x=int(input())
    arr=[int(input()) for i in range(x)]
    if(sum(arr)%x==0):
        print("YES")
    else:
        print("NO")