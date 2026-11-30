while True:
    a=input()
    cnt=len(a)+1
    if a=="0":
        break
    for i in a:
        if i=='1':
            cnt+=2
        elif i=='0':
            cnt+=4
        else:
            cnt+=3
    print(cnt)