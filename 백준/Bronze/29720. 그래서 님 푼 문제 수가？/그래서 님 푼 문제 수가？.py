import sys

def main():
    input_line = sys.stdin.readline().strip()
    n, m, k = map(int, input_line.split())

    min_val = max(0, n - m * k)
    max_val = max(0, n - m * k + m - 1)

    print(min_val, max_val)

if __name__ == "__main__":
    main()
