x=int(input())
y=int(input())
z=[]
for i in map(int,str(y)):
    z.append(i)

print(x*z[2])
print(x*z[1])
print(x*z[0])

p=(x*z[2])+10*(x*z[1])+100*(x*z[0])
print(p)