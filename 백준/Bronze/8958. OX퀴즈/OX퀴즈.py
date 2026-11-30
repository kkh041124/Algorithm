n=int(input())
for i in range(n):
    x=list(input())
    score = 0
    sum = 0
    for j in x:
        if j=='O':
            score += 1
            sum += score
        else:
            score = 0
    print(sum)