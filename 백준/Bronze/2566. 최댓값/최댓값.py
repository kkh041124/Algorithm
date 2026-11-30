arr=[list(map(int,input().split
())) for i in range(9)]

max_n=0
max_row,max_col=0,0
for i in range(9):
    for j in range(9):
        if max_n<=arr[i][j]:
            max_row=i+1
            max_col=j+1
            max_n=arr[i][j]
print(max_n)
print(max_row,max_col)