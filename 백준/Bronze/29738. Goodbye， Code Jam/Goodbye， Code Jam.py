n=int(input())
for i in range(1,n+1):
    a=int(input())
    if a>4500:
        print("Case #{}: ".format(i)+"Round 1")
    elif a>1000:
        print("Case #{}: ".format(i)+"Round 2")
    elif a>25:
        print("Case #{}: ".format(i)+"Round 3")
    else:
        print("Case #{}: ".format(i)+"World Finals")