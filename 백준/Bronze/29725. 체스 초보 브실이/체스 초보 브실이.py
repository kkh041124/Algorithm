def main():
    answer = 0

    score = [0, 1, 3, 3, 5, 9, 0, -1, -3, -3, -5, -9]
    chess = ['K', 'P', 'N', 'B', 'R', 'Q', 'k', 'p', 'n', 'b', 'r', 'q']

    for _ in range(8):
        line = input().strip()
        for c in line:
            for j in range(len(chess)):
                if c == chess[j]:
                    answer += score[j]
                    break

    print(answer)

if __name__ == "__main__":
    main()
