N, M = map(int, input().split())
x = list(map(int, input().split(' ')))
queue = [i for i in range(1, N+1)]

cnt = 0
for target in x:
    plus_index = queue.index(target) 
    minus_index = len(queue) - plus_index 
    steps = min(plus_index, minus_index) 

    if steps == plus_index: sign = 'plus' 
    else: sign = 'minus'

    if sign == 'plus':
        for _ in range(steps):
            temp = queue.pop(0)
            queue.append(temp)
    else:
        for _ in range(steps):
            temp = queue.pop(-1)
            queue.insert(0, temp)
    
    cnt += steps
    queue.pop(0)

print(cnt)