t = int(input())
change_money = [int(input()) for i in range(t)]
coin_types = [25,10,5,1]

for money in change_money:
    total = [0]*4
    while money:
        for j in range(len(coin_types)):
            total[j] =  money // coin_types[j]
            money %= coin_types[j]
    print(" ".join(map(str, total)))