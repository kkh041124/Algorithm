# 띠부띠부씰 개수 입력 받기
N = int(input())

# 띠부띠부씰 리스트 입력 받기
stickers = input()

# 각 알파벳별 띠부띠부씰 개수를 카운트
counts = {}
for sticker in stickers:
    counts[sticker] = counts.get(sticker, 0) + 1

# 필요한 알파벳 개수 계산
target_word = "BRONZESILVER"
needed_counts = {}
for letter in target_word:
    needed_counts[letter] = needed_counts.get(letter, 0) + 1

# 각 알파벳별로 최대로 만들 수 있는 단어 개수 계산
max_chips = float('inf')
for letter, count in needed_counts.items():
    if letter not in counts:
        max_chips = 0
        break
    max_chips = min(max_chips, counts[letter] // count)

# 결과 출력
print(max_chips)