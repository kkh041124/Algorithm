n=int(input())
arr_1=list(map(int,input().split()))
dict=dict()

for i in arr_1:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1

m=int(input())
arr_2=list(map(int,input().split()))
sum=[]
for i in arr_2:
    if i in dict:
        sum.append(dict[i])
    else:
        sum.append(0)
print(*sum)