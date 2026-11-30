# 각 윷짝의 결과를 입력 받습니다.
yut1 = input().split()
yut2 = input().split()
yut3 = input().split()

# 배(0)와 등(1)의 개수를 세는 함수를 정의합니다.
def count_yut(yut):
    return yut.count('0'), yut.count('1')

# 각 윷짝의 결과를 세고 결과를 저장합니다.
count1 = count_yut(yut1)
count2 = count_yut(yut2)
count3 = count_yut(yut3)

# 결과를 판정하는 함수를 정의합니다.
def determine_yut(count):
    if count == (1, 3):
        return 'A'
    elif count == (2, 2):
        return 'B'
    elif count == (3, 1):
        return 'C'
    elif count == (4, 0):
        return 'D'
    elif count == (0, 4):
        return 'E'

# 결과를 출력합니다.
print(determine_yut(count1))
print(determine_yut(count2))
print(determine_yut(count3))