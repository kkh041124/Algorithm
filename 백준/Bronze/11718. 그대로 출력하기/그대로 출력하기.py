cnt=0
while cnt<100:
    try:
        a=input()
        if a[0]==" " or a[-1] == " ":
            break
        print(a)
        cnt+=1
    except EOFError:
        break