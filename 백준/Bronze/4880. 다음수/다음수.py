while True:
    a1, a2,a3 = map(int,input().split())
    if a1==0 and a2==0 and a3==0:
        break
    else:
        if (a2-a1)==(a3-a2):
            print("AP {0}".format(a3+(a2-a1)))
        elif (a2/a1)*(a2/a1)==(a3/a1):
            print("GP {0}".format(int(a1*(a2/a1)**3)))