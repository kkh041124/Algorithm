import sys
input = sys.stdin.readline

n=int(input())
num_cards = list(map(int, input().split()))
m = int(input())
m_nums = list(map(int, input().split()))

check = {}

for card in num_cards:
    check[card] = 1

for num in m_nums:
    if check.get(num):
        print(1, end=" ")
    else:
        print(0, end=" ")