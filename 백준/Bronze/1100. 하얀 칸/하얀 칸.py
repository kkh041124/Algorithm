list=[]
for i in range(8):
    n=input()
    list.append(n)
cnt=0
for i in range(8):
    for j in range(8):
        if(list[i][j]=='F' and (i+j)%2==0):
            cnt+=1
print(cnt)