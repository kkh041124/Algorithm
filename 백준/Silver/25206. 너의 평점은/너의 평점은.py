rank=['A+', 'A0', 'B+', 'B0', 'C+', 'C0', 'D+', 'D0', 'F']
num=[4.5, 4.0, 3.5, 3.0, 2.5, 2.0, 1.5, 1.0, 0]

total_num=0
sum=0

for i in range(20):
    a,b,c=input().split()
    b=float(b)
    if c!='P':
        total_num += b
        sum += b*num[rank.index(c)]
print('%6f'%(sum/total_num))