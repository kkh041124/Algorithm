import sys
a,b=map(list,sys.stdin.readline().split())
a_arr=list(map(int,a))
b_arr=list(map(int,b))
print(sum(a_arr)*sum(b_arr))