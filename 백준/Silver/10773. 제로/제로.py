n=int(input())
list=[]
for i in range(n):
    x=int(input())
    if x!=0:
        list.append(x)
    else:
        list.pop()
print(sum(list))