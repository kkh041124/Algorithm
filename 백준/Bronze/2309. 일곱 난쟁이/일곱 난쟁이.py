import sys
input = sys.stdin.readline

dwarts = [int(input()) for i in range(9)]
h_total = sum(dwarts)
dwarts.sort(reverse=True)

for i in range(9):
    for j in range(i+1, 9):
        if h_total-dwarts[i]-dwarts[j] == 100:
            dwarts.pop(i)
            dwarts.pop(j-1)
            break
    else:
        continue
    break

dwarts.sort(reverse=False)
for i in dwarts:
    print(i)