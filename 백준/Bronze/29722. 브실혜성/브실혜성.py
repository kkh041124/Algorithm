def main():
    input_date = input().strip().split("-")
    y, m, d = int(input_date[0]), int(input_date[1]), int(input_date[2]) + int(input())

    while d > 30:
        d -= 30
        m += 1

    while m > 12:
        m -= 12
        y += 1

    print(f"{y}-{print_formatted(m)}-{print_formatted(d)}")

def print_formatted(n):
    return f"{n:02d}"

if __name__ == "__main__":
    main()
