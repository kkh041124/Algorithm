def gcd(n,m):
    while m>0:
        n,m=m,n%m
    return n
def lcd(n,m):
    return int((n*m)/gcd(n,m))
n,m=map(int,input().split())
print(gcd(n,m))
print(lcd(n,m))