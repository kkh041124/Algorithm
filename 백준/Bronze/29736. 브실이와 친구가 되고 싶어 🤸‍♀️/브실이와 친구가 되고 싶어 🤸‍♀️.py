# A, B 입력
A, B = map(int, input().split())

# K와 X 입력
K, X = map(int, input().split())

# 친구 수 초기화
friend_count = 0

# A부터 B까지 푼 문제 수를 비교하면서 친구 수를 센다
for i in range(A, B + 1):
    if abs(i - K) <= X:
        friend_count += 1

# 친구가 없는 경우 "IMPOSSIBLE" 출력
if friend_count == 0:
    print("IMPOSSIBLE")
else:
    print(friend_count)