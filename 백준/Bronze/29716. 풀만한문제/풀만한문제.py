# 잡초의 크기와 문제의 수 입력 받기
J, N = map(int, input().split())

# 풀만한 문제의 수 초기화
count = 0

# 문제 크기를 계산하고, 잡초의 크기보다 작은 풀만한 문제를 찾아 개수를 센다
for _ in range(N):
    problem = input().strip()  # 공백을 제거한 후 문제를 입력 받음
    problem_size = 0
    for char in problem:
        if char.isalpha():
            if char.isupper():
                problem_size += 4
            else:
                problem_size += 2
        elif char.isdigit():
            problem_size += 2
        else:  # 공백인 경우
            problem_size += 1

    if problem_size <= J:
        count += 1

# 결과 출력
print(count)