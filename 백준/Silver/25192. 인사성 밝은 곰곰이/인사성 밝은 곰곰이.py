n=int(input())
arr_set=set()
cnt=0
for i in range(n):
    a=input()
    if a=="ENTER":
        arr_set.clear()
        continue
    if a in arr_set:
        continue
    else:
        cnt+=1
        arr_set.add(a)
print(cnt)