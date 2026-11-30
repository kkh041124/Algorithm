n=int(input())
for i in range(n):
    a=input()
    if len(a)>1:
        print(a[0]+a[-1])
    else:
        print(a+a)