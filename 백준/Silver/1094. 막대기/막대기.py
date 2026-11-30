x=int(input())
list=[64,32,16,8,4,2,1]
cnt=0
for i in range(len(list)):
    if x>=list[i]:
        cnt +=1
        x-=list[i]
    if x==0:
        break
print(cnt)