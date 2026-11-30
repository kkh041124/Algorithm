def gcd(n,m):
    while m>0:
        n,m=m,n%m
    return n
def lcd(n,m):
    return int((n*m)/gcd(n,m))
num=int(input())
for i in range(num):
    n,m=map(int,input().split())
    print(lcd(n,m))