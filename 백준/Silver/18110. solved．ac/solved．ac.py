import sys
def round_fnc(n):
    if(n-int(n)>=0.5):
        return int(n)+1
    else:
        return int(n)
n=int(sys.stdin.readline())
if n:
    arr=[int(sys.stdin.readline()) for i in range(n)]
    arr.sort()
    avg=round_fnc(n*0.15)
    print(round_fnc(sum(arr[avg:-avg] if avg else arr)/(n-2*avg)))
else:
    print(0)