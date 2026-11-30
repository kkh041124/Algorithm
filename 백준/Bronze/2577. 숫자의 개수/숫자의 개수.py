a=int(input())
b=int(input())
c=int(input())
mul=str(a*b*c)
mul_cnt=0
one_cnt=0
two_cnt=0
thr_cnt=0
four_cnt=0
five_cnt=0
six_cnt=0
seven_cnt=0
eight_cnt=0
nine_cnt=0
for i in range(len(mul)):
    if '0' in mul[i]:
        mul_cnt+=1
    if '1' in mul[i]:
        one_cnt+=1
    if '2' in mul[i]:
        two_cnt+=1
    if '3' in mul[i]:
        thr_cnt+=1
    if '4' in mul[i]:
        four_cnt+=1
    if '5' in mul[i]:
        five_cnt+=1
    if '6' in mul[i]:
        six_cnt+=1
    if '7' in mul[i]:
        seven_cnt+=1
    if '8' in mul[i]:
        eight_cnt+=1
    if '9' in mul[i]:
        nine_cnt+=1
print(mul_cnt)
print(one_cnt)
print(two_cnt)
print(thr_cnt)
print(four_cnt)
print(five_cnt)
print(six_cnt)
print(seven_cnt)
print(eight_cnt)
print(nine_cnt)

