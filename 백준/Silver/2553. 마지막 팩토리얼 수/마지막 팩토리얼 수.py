n=int(input())
cnt=1
for i in range(1,n+1):
    cnt*=i
cnt=list(str(cnt))
cnt.reverse()
for i in cnt:
    if i!="0":
        print(i)
        break