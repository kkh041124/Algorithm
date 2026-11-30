arr=['a', 'e', 'i', 'o', 'u']
cnt=0
while True:
    cnt=0
    a=input()
    a=a.lower()
    if a=="#":
        break
    for i in a:
        if i in arr:
            cnt+=1
    print(cnt)