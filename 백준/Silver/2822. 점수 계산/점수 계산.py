arr=[int(input()) for i in range(8)]
sum_arr=sorted(arr,reverse=True)
arr_2=[]
for i in sum_arr[:5]:
    arr_2.append(arr.index(i)+1)
print(sum(sum_arr[:5]))
arr_2.sort()
print(*(arr_2))