str = list(input())
list=[]
ans=[]

for i in range(1,len(str)-1):
    for j in range(i+1,len(str)):
        a=str[:i]
        b=str[i:j]
        c=str[j:]
        a.reverse()
        b.reverse()
        c.reverse()
        list.append(a + b + c)

for i in list:
    ans.append(''.join(i))
print(sorted(ans)[0])