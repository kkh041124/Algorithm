N,K = map(int,input().split())
list = [i for i in range(1,N+1)]

answer = []
num = 0

for t in range(N):
    num += K-1  
    if num >= len(list):   
        num = num%len(list)
 
    answer.append(str(list.pop(num)))
print("<",", ".join(answer)[:],">", sep='')