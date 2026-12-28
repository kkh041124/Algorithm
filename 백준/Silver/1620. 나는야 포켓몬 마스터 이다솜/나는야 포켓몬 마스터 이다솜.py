import sys
input = sys.stdin.readline

n, m = map(int, input().split())
pocketmons_num = {}
pocketmons_name = {}
for i in range(n):
    pocketmon =input().strip()
    pocketmons_name[pocketmon] = i+1
    pocketmons_num[i+1] = pocketmon


for i in range(m):
    qs = input().strip()
    if qs.isdigit():
        print(pocketmons_num[int(qs)])
    else:
        print(pocketmons_name[qs])