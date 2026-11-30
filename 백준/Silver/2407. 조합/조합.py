from fractions import Fraction
def fac(i):
    if i<1:
        return 1
    else:
        return fac(i-1)*i
n,m=map(int,input().split())
print(Fraction(fac(n),(fac(m)*fac(n-m))))