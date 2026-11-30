arr=[int(input()) for i in range(5)]
sum=[]
for i in arr[:3]:
    for j in arr[3:]:
        sum.append(i+j)    
print(min(sum)-50)