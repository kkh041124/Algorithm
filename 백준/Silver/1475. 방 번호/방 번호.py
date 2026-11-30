n = input() 
count = [0] * 10 

for i in n:
    count[int(i)] += 1

count[6] = (count[6] + count[9] + 1) // 2
count[9] = 0

max_count = max(count)

print(max_count)