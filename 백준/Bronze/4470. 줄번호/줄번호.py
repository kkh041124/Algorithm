x=int(input())
list=[]
for i in range(x):
    a=input()
    list.append(a)
for i in range(x):
    print("{0}.".format(i+1),list[i])