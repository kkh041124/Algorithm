def fac(n):

    if n>1:
        return n*fac(n-1)
    else:
        return 1
a=int(input())
list=list(str(fac(a)))
cnt=0
n=len(list)
for i in range(1,n+1):
    if list[-i]=='0':
        cnt+=1
    else:
        break
print(cnt)



