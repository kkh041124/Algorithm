a,b,c=map(int,input().split())
x,y,z=map(int,input().split())
t=min(a/x,b/y,c/z)
print(a-x*t,b-y*t,c-z*t)