n=int(input())
x = list(map(int, input().split()))[ : n]
max=x[0]
min=x[0]
for i in x[1:]:
    if i>max:
        max=i
    elif i<min:
        min=i
print(min,max)

