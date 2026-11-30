arr=[]
for i in range(4):
    a,b=map(int,input().split())
    arr.append([a,b])
cnt=0
max_arr=[]
for i in range(4):
    cnt=cnt+arr[i][1]-arr[i][0]
    max_arr.append(cnt)
print(max(max_arr))